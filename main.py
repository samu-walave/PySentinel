import json
import os
import sys
from datetime import datetime

from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck
from config import load_config


def save_history(results):
    history = []

    if os.path.exists("history.json"):
        try:
            with open("history.json", "r") as file:
                history = json.load(file)
            if not isinstance(history, list):
                history = []
        except (json.JSONDecodeError, OSError):
            history = []

    history.append({
        "time": datetime.now().isoformat(),
        "results": results
    })

    history = history[-50:]

    with open("history.json", "w") as file:
        json.dump(history, file, indent=4)


def show_summary():
    if not os.path.exists("history.json"):
        print("No history available.")
        return

    try:
        with open("history.json", "r") as file:
            history = json.load(file)
    except (json.JSONDecodeError, OSError):
        print("History file is empty or invalid.")
        return

    failures = {}

    for run in history:
        for result in run["results"]:
            name = result["name"]
            failures.setdefault(name, 0)
            if result["status"] == "FAIL":
                failures[name] += 1

    print("\nPySentinel Failure Summary")
    print("-" * 35)

    for name, count in failures.items():
        print(f"{name}: {count} failures")


def main():
    os.system("")

    if "--summary" in sys.argv:
        show_summary()
        return

    try:
        settings = load_config()
    except (OSError, json.JSONDecodeError) as error:
        print("Configuration error:", error)
        return

    checks = [
        DiskSpaceCheck(
            settings["disk_path"],
            settings["min_free_percent"]
        )
    ]

    for folder in settings["folders"]:
        checks.append(
            FolderSizeCheck(folder, settings["max_folder_mb"])
        )
        checks.append(
            LargeFileCheck(folder, settings["max_file_mb"])
        )

    results = []

    print("\nPySentinel System Health Report")
    print("Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("-" * 45)

    colors = {
        "OK": "\033[92m",
        "WARN": "\033[93m",
        "FAIL": "\033[91m"
    }

    for check in checks:
        result = check.run()
        results.append(result)
        color = colors.get(result["status"], "")
        reset = "\033[0m"
        print(
            f"{color}{result['status']}: "
            f"{result['name']} - {result['detail']}{reset}"
        )

    save_history(results)
    print("\nResults saved to history.json")


if __name__ == "__main__":
    main()
