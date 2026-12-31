import os
import shutil


class Check:
    def __init__(self, name):
        self.name = name

    def run(self):
        return {
            "name": self.name,
            "status": "OK",
            "detail": "Check completed"
        }


class DiskSpaceCheck(Check):
    def __init__(self, path, min_free_percent):
        super().__init__("Disk Space")
        self.path = path
        self.min_free_percent = min_free_percent

    def run(self):
        try:
            total, used, free = shutil.disk_usage(self.path)
            free_percent = (free / total) * 100

            if free_percent < self.min_free_percent:
                status = "FAIL"
            elif free_percent < self.min_free_percent + 10:
                status = "WARN"
            else:
                status = "OK"

            return {
                "name": self.name,
                "status": status,
                "detail": f"Free space: {free_percent:.2f}%"
            }
        except OSError as error:
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": str(error)
            }


class FolderSizeCheck(Check):
    def __init__(self, path, max_folder_mb):
        super().__init__("Folder Size")
        self.path = path
        self.max_folder_mb = max_folder_mb

    def run(self):
        if not os.path.isdir(self.path):
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": "Folder not found"
            }

        total_size = 0
        for root, dirs, files in os.walk(self.path):
            for name in files:
                filepath = os.path.join(root, name)
                try:
                    total_size += os.path.getsize(filepath)
                except OSError:
                    continue

        size_mb = total_size / (1024 * 1024)

        if size_mb > self.max_folder_mb:
            status = "FAIL"
        elif size_mb > self.max_folder_mb * 0.8:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Folder size: {size_mb:.2f} MB"
        }


class LargeFileCheck(Check):
    def __init__(self, path, max_file_mb):
        super().__init__("Large Files")
        self.path = path
        self.max_file_mb = max_file_mb

    def run(self):
        if not os.path.isdir(self.path):
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": "Folder not found"
            }

        largest = []
        for root, dirs, files in os.walk(self.path):
            for name in files:
                filepath = os.path.join(root, name)
                try:
                    size = os.path.getsize(filepath)
                    largest.append((size, filepath))
                except OSError:
                    continue

        largest.sort(reverse=True)
        biggest = largest[:5]

        large_files = [
            (size, filepath)
            for size, filepath in biggest
            if size > self.max_file_mb * 1024 * 1024
        ]

        near_limit = [
            (size, filepath)
            for size, filepath in biggest
            if size > self.max_file_mb * 0.8 * 1024 * 1024
        ]

        if large_files:
            status = "FAIL"
        elif near_limit:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Found {len(large_files)} large files"
        }
