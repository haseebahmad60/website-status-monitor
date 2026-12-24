# Website Status Monitor

[![CI](https://github.com/haseebahmad60/website-status-monitor/actions/workflows/ci.yml/badge.svg)](https://github.com/haseebahmad60/website-status-monitor/actions/workflows/ci.yml)

A Python command-line utility that checks one website or a file of targets, measures response time, classifies common failures, and appends a local run log.

I built it as an automation exercise to practice HTTP requests, command-line options, exit codes, configuration, and failure handling.

## Features

- Checks a single target with `--website` or reads one URL per line from a file
- Adds an `https://` scheme when a target does not include one
- Measures response time and reports HTTP status
- Separates connection errors, timeouts, invalid URLs, and server errors
- Supports custom target and log paths
- Provides optional verbose output and a run summary
- Returns `0` when every site is up, `1` when any is not, and `2` when there is nothing valid to check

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
--- Run Started: 2026-08-12 10:30:00 ---
https://github.com -> UP - 0.23s
https://google.com -> UP - 0.12s
https://invalid-domain.example -> DOWN
--- Summary ---
Total websites checked: 3
UP: 2
ISSUE: 0
DOWN: 1
TIMEOUT: 0
INVALID URL: 0
--- End of Run ---
```

Timings and statuses depend on the network and target servers. `ISSUE` means the server answered with a status other than 200.

## Tests

The tests replace network calls with fakes, so they run offline:

```powershell
pip install pytest
python -m pytest
```

## Project structure

```text
|-- monitor.py      # CLI, request workflow, classification, and summary
|-- config.py       # Default timeout and file paths
|-- web.txt         # Example target list
|-- tests/          # Offline tests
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
- There are no retries, alerts, or historical metrics yet.
- This is a learning utility, not a replacement for a production monitoring platform.
