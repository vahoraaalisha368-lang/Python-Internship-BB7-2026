from flask import Flask, render_template, request, redirect, url_for
import shutil
import zipfile
import logging
import threading
from pathlib import Path
from datetime import datetime

app = Flask(__name__)

logging.basicConfig(
    filename="backup.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

stop_event = threading.Event()
backup_thread = None
backup_status = "Backup Not Started"


def create_backup(source, destination, choice):

    folder_name = source.name
    current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    if choice == "1":

        backup_path = destination / f"{folder_name}_{current_time}"
        shutil.copytree(source, backup_path)

    else:

        backup_path = destination / f"{folder_name}_{current_time}.zip"

        with zipfile.ZipFile(
            backup_path, "w", zipfile.ZIP_DEFLATED
        ) as zip_file:

            for file in source.rglob("*"):
                if file.is_file():
                    zip_file.write(file, file.relative_to(source))

    logging.info("Backup completed: %s", backup_path)
    return backup_path


def backup_loop(source, destination, choice):

    global backup_status

    while not stop_event.is_set():

        try:
            path = create_backup(source, destination, choice)
            backup_status = f"Backup Successful: {path}"

        except Exception as error:
            backup_status = f"Backup Failed: {error}"
            logging.error("Backup failed: %s", error)

        # Wait 5 minutes or stop if requested
        if stop_event.wait(300):
            break


@app.route("/", methods=["GET", "POST"])
def home():

    global backup_thread, backup_status

    if request.method == "POST":

        action = request.form.get("action")

        if action == "start":

            if backup_thread is not None and backup_thread.is_alive():
                backup_status = "Backup is already running!"

            else:

                source = Path(request.form["source"]).expanduser()
                destination = Path(request.form["destination"]).expanduser()
                choice = request.form["choice"]

                if not source.exists() or not source.is_dir():
                    backup_status = "Error: Source folder does not exist!"

                elif choice not in ("1", "2"):
                    backup_status = "Error: Invalid backup choice!"

                else:

                    source = source.resolve()
                    destination = destination.resolve()

                    if source == destination:
                        backup_status = "Error: Source and destination cannot be same!"

                    elif destination.is_relative_to(source):
                        backup_status = "Error: Backup folder cannot be inside source!"

                    else:

                        destination.mkdir(parents=True, exist_ok=True)

                        stop_event.clear()

                        backup_thread = threading.Thread(
                            target=backup_loop,
                            args=(source, destination, choice),
                            daemon=True
                        )

                        backup_thread.start()
                        backup_status = "Automatic Backup Started!"

        elif action == "stop":

            stop_event.set()
            backup_status = "Backup Stopped!"

        return redirect(url_for("home"))

    return render_template("index.html", status=backup_status)


if __name__ == '__main__':
    app.run(debug=True)