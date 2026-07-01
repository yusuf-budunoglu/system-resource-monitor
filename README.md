# System Resource Monitor

A lightweight Python-based tool designed to monitor system performance (CPU and RAM) in real-time. It logs data locally and simultaneously provisions an SQLite database to store metrics for further analysis.

## Features
- **Real-time Monitoring:** Tracks CPU and RAM usage using the `psutil` library.
- **Dual Logging:** 
    - Saves activity logs to `system_activity.log` for quick inspection.
    - Stores structured data in `system_logs.db` (SQLite) for query-based analysis.
- **Clean Architecture:** Modular design with separate functions for database initialization and resource logging.

## Tech Stack
- **Language:** Python
- **Database:** SQLite
- **Libraries:** `psutil`, `sqlite3`, `datetime`, `time`

## How to Run
1. Ensure you have Python installed.
2. Install the required dependency:
   ```bash
   pip install psutil
