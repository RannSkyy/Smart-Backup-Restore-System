import os
import shutil
import hashlib
import json
from datetime import datetime
import tkinter as tk
from tkinter import filedialog, messagebox

BACKUP_DIR = "backup_data"
RESTORE_DIR = "restore_output"
METADATA_FILE = "backup_metadata.json"


def hash_file(filepath):
    sha256 = hashlib.sha256()
    with open(filepath, "rb") as f:
        for block in iter(lambda: f.read(4096), b""):
            sha256.update(block)
    return sha256.hexdigest()


def load_metadata():
    if os.path.exists(METADATA_FILE):
        with open(METADATA_FILE, "r") as f:
            return json.load(f)
    return {}


def save_metadata(data):
    with open(METADATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def smart_backup(source_folder, status_label):
    os.makedirs(BACKUP_DIR, exist_ok=True)
    metadata = load_metadata()

    backup_time = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = os.path.join(BACKUP_DIR, backup_time)
    os.makedirs(backup_path)

    new_files = 0

    for root, _, files in os.walk(source_folder):
        for file in files:
            src_file = os.path.join(root, file)
            relative_path = os.path.relpath(src_file, source_folder)
            file_hash = hash_file(src_file)

            if relative_path not in metadata or metadata[relative_path]["hash"] != file_hash:
                dest_file = os.path.join(backup_path, relative_path)
                os.makedirs(os.path.dirname(dest_file), exist_ok=True)
                shutil.copy2(src_file, dest_file)

                metadata[relative_path] = {
                    "hash": file_hash,
                    "last_backup": backup_time
                }
                new_files += 1

    save_metadata(metadata)
    status_label.config(text=f"Status: Backup selesai ({new_files} file dibackup)")


def restore_backup(status_label):
    metadata = load_metadata()
    os.makedirs(RESTORE_DIR, exist_ok=True)

    if not metadata:
        messagebox.showwarning("Peringatan", "Belum ada data backup.")
        return

    for file, info in metadata.items():
        backup_version = info["last_backup"]
        backup_file = os.path.join(BACKUP_DIR, backup_version, file)

        if os.path.exists(backup_file):
            restore_file = os.path.join(RESTORE_DIR, file)
            os.makedirs(os.path.dirname(restore_file), exist_ok=True)
            shutil.copy2(backup_file, restore_file)

    status_label.config(text="Status: Restore selesai")


def choose_folder(label):
    folder = filedialog.askdirectory()
    if folder:
        label.config(text=folder)
        return folder
    return None


# ===== GUI =====
root = tk.Tk()
root.title("Smart Backup & Restore System")
root.geometry("500x300")
root.resizable(False, False)

selected_folder = {"path": None}

title = tk.Label(root, text="SMART BACKUP & RESTORE", font=("Arial", 16, "bold"))
title.pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=5)

tk.Label(frame, text="Folder yang dipilih:").pack(anchor="w")
folder_label = tk.Label(frame, text="-", width=60, anchor="w", relief="sunken")
folder_label.pack(pady=5)

def select_folder():
    path = choose_folder(folder_label)
    selected_folder["path"] = path

btn_select = tk.Button(root, text="Pilih Folder", width=20, command=select_folder)
btn_select.pack(pady=5)

btn_backup = tk.Button(
    root,
    text="Backup Sekarang",
    width=20,
    command=lambda: smart_backup(selected_folder["path"], status_label)
    if selected_folder["path"] else messagebox.showerror("Error", "Pilih folder dulu")
)
btn_backup.pack(pady=5)

btn_restore = tk.Button(
    root,
    text="Restore Backup",
    width=20,
    command=lambda: restore_backup(status_label)
)
btn_restore.pack(pady=5)

status_label = tk.Label(root, text="Status: Menunggu aksi", fg="blue")
status_label.pack(pady=15)

root.mainloop()