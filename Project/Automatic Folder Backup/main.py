import shutil
import zipfile
import time
from pathlib import Path
from datetime import datetime
import logging

# Logging Setup
logging.basicConfig(
    filename="backup.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


def automatic_backup(source, destination, choice):

    folder_name = source.name
    current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    try:

        if choice == "1":

            backup_path = destination / f"{folder_name}_{current_time}"

            shutil.copytree(source, backup_path)

            print("\nFolder Backup Successfully Created!")
            print("Backup Location:", backup_path)

        elif choice == "2":

            backup_path = destination / f"{folder_name}_{current_time}.zip"
            temp_path = destination / f"{folder_name}_{current_time}.tmp"

            try:
                with zipfile.ZipFile(
                    temp_path, "w", zipfile.ZIP_DEFLATED
                ) as zip_file:

                    for file in source.rglob("*"):
                        if file.is_file():
                            zip_file.write(
                                file, file.relative_to(source)
                            )

                temp_path.replace(backup_path)

            except Exception:
                temp_path.unlink(missing_ok=True)
                raise

            print("\nZIP Backup Successfully Created!")
            print("Backup Location:", backup_path)

        logging.info("Backup completed: %s", backup_path)

    except Exception as error:

        print("\nBackup Failed:", error)
        logging.error("Backup failed: %s", error)


# Main Program
print("\n===== AUTOMATIC FOLDER BACKUP =====")

source = Path(input("Enter Source Folder Path: ").strip().strip('"'))
destination = Path(input("Enter Backup Folder Path: ").strip().strip('"'))

# Check Source
if not source.exists() or not source.is_dir():
    print("Error: Source folder does not exist!")
    raise SystemExit

source = source.resolve()
destination = destination.resolve()

# Check Destination
if source == destination:
    print("Error: Source and destination cannot be same!")
    raise SystemExit

if destination.is_relative_to(source):
    print("Error: Backup folder cannot be inside source folder!")
    raise SystemExit

destination.mkdir(parents=True, exist_ok=True)

# Backup Choice
print("\n1. Copy Backup")
print("2. ZIP Backup")

choice = input("Enter your choice: ").strip()

if choice not in ("1", "2"):
    print("Invalid Choice!")
    raise SystemExit

# Timer
print("\nAutomatic Backup Started!")
print("Backup will run every 5 minutes.")

while True:

    automatic_backup(source, destination, choice)

    print("\nNext backup after 5 minutes...")

    try:
        time.sleep(300)

    except KeyboardInterrupt:
        print("\nAutomatic Backup Stopped!")
        break