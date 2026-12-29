import os
import shutil
from datetime import datetime


def human_size(num_bytes):
    units = ["B", "KB", "MB", "GB", "TB"]

    size = float(num_bytes)

    for unit in units:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024

    return f"{size:.2f} PB"


def disk_usage(path):
    total, used, free = shutil.disk_usage(path)

    return total, used, free


def folder_size(path):
    total_size = 0

    for root, dirs, files in os.walk(path):
        for name in files:
            filepath = os.path.join(root, name)

            try:
                total_size += os.path.getsize(filepath)
            except (PermissionError, OSError):
                continue

    return total_size


def largest_files(path, n):
    file_list = []

    for root, dirs, files in os.walk(path):
        for name in files:
            filepath = os.path.join(root, name)

            try:
                size = os.path.getsize(filepath)
                file_list.append((size, filepath))
            except (PermissionError, OSError):
                continue

    file_list.sort(reverse=True)

    return file_list[:n]


def main():

    print("\n===== PySentinel System Health Report =====")

    folder = input("Enter folder path to scan (Press Enter for current folder): ")

    if not folder:
        folder = os.getcwd()

    if not os.path.isdir(folder):
        print("Error: Folder does not exist!")
        return

    total, used, free = disk_usage(folder)

    folder_total = folder_size(folder)

    top_files = largest_files(folder, 5)

    free_percent = (free / total) * 100

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n========== SYSTEM HEALTH REPORT ==========")

    print("Date and Time:", timestamp)

    print("\n--- Disk Usage ---")
    print("Total Space:", human_size(total))
    print("Used Space:", human_size(used))
    print("Free Space:", human_size(free))
    print("Free Disk Percentage:", f"{free_percent:.2f}%")

    print("\n--- Folder Information ---")
    print("Scanned Folder:", folder)
    print("Folder Size:", human_size(folder_total))

    print("\n--- Top 5 Largest Files ---")

    for size, filepath in top_files:
        print(human_size(size), "-", filepath)

    with open("health_log.txt", "a") as log:
        log.write(
            f"{timestamp} | Free Disk: {free_percent:.2f}% | "
            f"Folder Size: {human_size(folder_total)}\n"
        )

    print("\nHealth report saved to health_log.txt")

    print("\n========== SCAN COMPLETED ==========")


if __name__ == "__main__":
    main()