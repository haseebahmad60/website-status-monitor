# Website Status Monitor

A Python command-line utility that checks one website or a file of targets, measures response time, classifies common failures, and appends a local run log.

I built it as an automation exercise to practice HTTP requests, command-line options, exit codes, configuration, and failure handling.

## Features

- Checks a single target with `--website` or reads one URL per line from a file
- Adds an `https://` scheme when a target does not include one
- Measures response time and reports HTTP status
- Separates connection errors, timeouts, invalid URLs, and server errors
- Supports custom target and log paths
- Provides optional verbose output and a run summary
- Returns an exit code that can be used by shell scripts

## Setup

```powershell
git clone https://github.com/haseebahmad60/website-status-monitor.git
cd website-status-monitor
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage

Check the targets in the bundled `web.txt` file:

```powershell
python monitor.py
```

Check one website:

```powershell
python monitor.py --website github.com
```

Use custom files or verbose output:

```powershell
python monitor.py --file websites.txt --log logs/monitor.log --verbose
```

Run `python monitor.py --help` for the complete option list.

## Example output

```text
WEBSITE STATUS MONITOR
Source: File (web.txt)
Total URLs: 3

google.com -> UP - 0.12s
github.com -> UP - 0.23s
invalid-domain.example -> DOWN

Total Checked:   3
Successful (UP): 2
Failed/Issues:   1
```

Exact timings and statuses depend on the network and target servers.

## Project structure

```text
|-- monitor.py      # CLI, request workflow, classification, and summary
|-- config.py       # Default timeout and file paths
|-- web.txt         # Example target list
|-- notes.md        # Learning notes and design decisions
|-- requirements.txt
`-- README.md
```

The monitor log is generated locally and excluded from Git.

## Concepts demonstrated

- HTTP requests and timeouts with `requests`
- URL normalization and exception handling
- CLI design with `argparse`
- Configuration constants and `pathlib`
- Timestamped logs, summaries, and process exit codes

## Limitations

- Checks run sequentially, so large target lists can be slow.
- A successful HTTP response only confirms that a server responded; it does not validate page content or application health.
- There are no retries, alerts, historical metrics, or automated tests yet.
- This is a learning utility, not a replacement for a production monitoring platform.
