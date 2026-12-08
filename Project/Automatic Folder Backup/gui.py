import tkinter as tk
from tkinter import filedialog, messagebox
import shutil
from pathlib import Path
from datetime import datetime


# Main Window
root = tk.Tk()
root.title("Automatic Folder Backup")
root.geometry("550x450")
root.config(bg="#f0f0f0")

source_path = tk.StringVar()
backup_path = tk.StringVar()
backup_type = tk.StringVar(value="Copy")


# Select Source Folder
def select_source():
    folder = filedialog.askdirectory(
        title="Select Source Folder"
    )
    if folder:
        source_path.set(folder)


# Select Backup Folder
def select_backup():
    folder = filedialog.askdirectory(
        title="Select Backup Folder"
    )
    if folder:
        backup_path.set(folder)


# Backup Function
def create_backup():
    source = Path(source_path.get())
    destination = Path(backup_path.get())

    if not source.is_dir():
        messagebox.showerror(
            "Error", "Please select a valid Source Folder"
        )
        return

    if not backup_path.get() or not destination.is_dir():
        messagebox.showerror(
            "Error", "Please select a valid Backup Folder"
        )
        return

    source = source.resolve()
    destination = destination.resolve()

    if source == destination:
        messagebox.showerror(
            "Error", "Source and Backup folders cannot be same"
        )
        return

    if destination.is_relative_to(source):
        messagebox.showerror(
            "Error", "Backup folder cannot be inside Source folder"
        )
        return

    timestamp = datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S"
    )

    try:
        if backup_type.get() == "Copy":
            backup_name = f"{source.name}_{timestamp}"
            backup_location = destination / backup_name

            shutil.copytree(source, backup_location)

        else:
            backup_name = f"{source.name}_{timestamp}"
            zip_location = destination / backup_name

            shutil.make_archive(
                str(zip_location),
                "zip",
                root_dir=source
            )

        messagebox.showinfo(
            "Success", "Backup Created Successfully!"
        )

        status_label.config(
            text="Status: Backup Completed Successfully!",
            fg="green"
        )

    except Exception as e:
        messagebox.showerror("Backup Error", str(e))


# Heading
heading = tk.Label(
    root,
    text="AUTOMATIC FOLDER BACKUP",
    font=("Arial", 18, "bold"),
    bg="#f0f0f0",
    fg="#1a237e"
)
heading.pack(pady=20)


# Source Folder
tk.Label(
    root,
    text="Source Folder:",
    font=("Arial", 11),
    bg="#f0f0f0"
).pack()

tk.Entry(
    root,
    textvariable=source_path,
    width=45
).pack(pady=5)

tk.Button(
    root,
    text="Browse Source",
    command=select_source
).pack(pady=5)


# Backup Folder
tk.Label(
    root,
    text="Backup Folder:",
    font=("Arial", 11),
    bg="#f0f0f0"
).pack(pady=5)

tk.Entry(
    root,
    textvariable=backup_path,
    width=45
).pack(pady=5)


tk.Button(
    root,
    text="Browse Backup",
    command=select_backup
).pack(pady=5)


# Backup Type
tk.Label(
    root,
    text="Select Backup Type:",
    font=("Arial", 11),
    bg="#f0f0f0"
).pack(pady=10)

tk.Radiobutton(
    root,
    text="Copy Backup",
    variable=backup_type,
    value="Copy",
    bg="#f0f0f0"
).pack()

tk.Radiobutton(
    root,
    text="ZIP Backup",
    variable=backup_type,
    value="ZIP",
    bg="#f0f0f0"
).pack()


# Backup Button
tk.Button(
    root,
    text="BACKUP NOW",
    command=create_backup,
    bg="#1565c0",
    fg="white",
    font=("Arial", 12, "bold"),
    width=20
).pack(pady=20)


# Status
status_label = tk.Label(
    root,
    text="Status: Waiting for Backup",
    font=("Arial", 10),
    bg="#f0f0f0"
)
status_label.pack()


# Run GUI
root.mainloop()