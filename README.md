PySentinel – System Health Monitor

Overview

PySentinel is a Python-based system monitoring tool that checks disk space, folder size, and large files.

Week 2 – Configurable Checks with Classes

In Week 2, I improved PySentinel by using Python classes and JSON configuration.

Features

- Disk space monitoring
- Folder size monitoring
- Large file detection
- Configurable warning and failure thresholds
- JSON configuration file
- Colored status output (OK, WARN, FAIL)
- Run history saved in history.json
- Keeps the last 50 runs
- Failure summary using --summary

Project Files

- checks.py – Contains monitoring check classes.
- config.py – Loads JSON configuration.
- config.json – Stores monitoring settings and thresholds.
- main.py – Runs checks and saves history.
- history.json – Stores previous results.
- monitor.py – Original Week 1 monitoring script.

How to Run

Run the monitoring tool:

python main.py

View the failure summary:

python main.py --summary

Technologies Used

- Python
- JSON
- Object-Oriented Programming
- Python Standard Library

Internship Progress

- Completed Week 1: System Health Snapshot.
- Completed Week 2: Configurable Checks with Classes.

Author

Samu Walave
