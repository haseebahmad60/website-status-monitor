# Website Status Monitor

A high-quality, production-ready Python command-line automation utility designed to monitor website availability, measure server response times, and log run summaries. Developed as part of a Python automation portfolio.

---

## 📋 Project Overview

This utility was created to solve the need for a lightweight, dependency-light monitoring agent that can be scheduled via CRON, used ad-hoc in DevOps workflows, or integrated into deployment pipelines. It monitors websites listed in a text file or passed directly via CLI, classifies failures into distinct buckets (Down, Timeouts, Server Issues, Invalid URLs), and maintains persistent run history logs.

---

## ✨ Features

- **Double-Mode Input**: Check a single site directly (`--website`) or process a batch list from a text file (`--file`).
- **Resilient Exception Handling**: Safely catches connection losses, domain resolution failures, syntax invalidities, and timeouts without crashing the script.
- **Detailed Log Auditing**: Tracks check history in a persistent log file with full run start/end times and individual query timestamps.
- **Custom Config & Constant Swapping**: Set default timeouts and file paths centrally in `config.py`.
- **Dynamic Startup Banner**: Provides visual clarity on execution settings, source data, and total URL load counts.
- **Strict Exit Status Compliance**: Returns standardized POSIX-compliant exit codes for automation pipeline integration.

---

## 🛠️ Requirements

- Python 3.8+
- External libraries listed in `requirements.txt` (specifically `requests`).

---

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/website-status-monitor.git
   cd website-status-monitor
   ```

2. **Set up a Virtual Environment (Optional but Recommended)**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 💻 How to Run

### Run with Default Settings
Reads targets from the default `web.txt` and appends output to `monitor_log.txt`:
```bash
python monitor.py
```

### Check a Single Website Directly
```bash
python monitor.py --website google.com
```

### Run with Verbose Detail
Enables per-site query timestamps and response timings in the CLI console:
```bash
python monitor.py --verbose
```

### Run with Custom Paths
```bash
python monitor.py --file my_websites.txt --log logs/audit.log
```

---

## 📄 Example Output

```text
==================================================
             WEBSITE STATUS MONITOR
                  Version 1.0
==================================================
[+] Start Time: 2026-07-17 15:44:50
[+] Source:     File (web.txt)
[+] Total URLs: 3
==================================================
google.com -> UP - 0.12s
github.com -> UP - 0.23s
invalid-domain-xyz.com -> DOWN

--------------------------------------------------
                   RUN SUMMARY
--------------------------------------------------
Total Checked:   3
Successful (UP): 2
Failed/Issues:   1
  - Connection Down: 1
  - Timeouts:        0
  - Invalid URLs:    0
  - Server Issues:   0
--------------------------------------------------
[+] End Time: 2026-07-17 15:45:02
==================================================
```

---

## 📂 Project Structure

```text
website-status-checker/
│
├── monitor.py           # Core logic containing CLI parsing, ping runs, and error classification.
├── config.py            # Global constant parameters (timeouts, target file defaults).
├── web.txt              # Standard target database containing URLs to check (one per line).
├── requirements.txt     # Pinpoints external library requirements.
├── README.md            # Comprehensive project introduction and instructions.
├── notes.md             # Developer logs, key concept summaries, and learnings.
├── monitor_log.txt      # Automated runtime history audits (created dynamically).
└── __pycache__/         # Python compiled bytecode folder.
```

---

## 🛣️ Future Improvements

- **Email/Slack Alerting**: Send automated notifications when a mission-critical URL fails.
- **Concurrent Checkers**: Use python `asyncio` or thread pooling to scan hundreds of sites concurrently.
- **HTML Dashboard Generation**: Build a secondary script to compile the text logs into a rich HTML visualization dashboard.
