"""Check whether websites respond, and log the results."""
import argparse
import sys
from datetime import datetime
from pathlib import Path

import requests

import config

STATUSES = ("UP", "ISSUE", "DOWN", "TIMEOUT", "INVALID URL")


def get_arguments(argv=None):
    parser = argparse.ArgumentParser(description="Website Status Checker")
    parser.add_argument(
        "--file",
        default=config.INPUT_FILE,
        help="path to the file containing list of websites to monitor",
    )
    parser.add_argument("--website", help="url of the website to check")
    parser.add_argument(
        "--log", default=config.LOG_FILE, help="path to the log file"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="show detailed output for each website",
    )
    return parser.parse_args(argv)


def normalize_url(url):
    """Add https:// when the target has no scheme."""
    url = url.strip()
    return url if "://" in url else f"https://{url}"


def load_websites(file_path):
    """Return the non-blank lines of a target file."""
    lines = Path(file_path).read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip()]


def check_website(url):
    """Return (status, response time in seconds or None)."""
    try:
        response = requests.get(url, timeout=config.TIMEOUT)
    except requests.exceptions.Timeout:
        return "TIMEOUT", None
    except (
        requests.exceptions.InvalidURL,
        requests.exceptions.InvalidSchema,
        requests.exceptions.MissingSchema,
    ):
        return "INVALID URL", None
    except requests.RequestException:
        return "DOWN", None
    status = "UP" if response.status_code == 200 else "ISSUE"
    return status, response.elapsed.total_seconds()


def format_result(url, status, response_time, verbose=False):
    if verbose:
        timing = "N/A" if response_time is None else f"{response_time:.2f}s"
        now = datetime.now().strftime("%H:%M:%S")
        return f"[{now}] {url} -> {status} (Response Time: {timing})"
    timing = "" if response_time is None else f" - {response_time:.2f}s"
    return f"{url} -> {status}{timing}"


def log_result(text, log_file_path):
    path = Path(log_file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as file:
        file.write(text + "\n")


def run(websites, log_file_path, verbose=False):
    """Check every unique target and return the number of each status."""
    counts = dict.fromkeys(STATUSES, 0)

    def report(text):
        print(text)
        log_result(text, log_file_path)

    report(f"--- Run Started: {datetime.now():%Y-%m-%d %H:%M:%S} ---")
    for url in sorted({normalize_url(site) for site in websites}):
        status, response_time = check_website(url)
        counts[status] += 1
        report(format_result(url, status, response_time, verbose))

    report("--- Summary ---")
    report(f"Total websites checked: {sum(counts.values())}")
    for status in STATUSES:
        report(f"{status}: {counts[status]}")
    report("--- End of Run ---")
    return counts


def main(argv=None):
    """Return 0 if every site is up, 1 if any is not, 2 for bad input."""
    args = get_arguments(argv)
    if args.website:
        websites = [args.website]
    else:
        try:
            websites = load_websites(args.file)
        except OSError as error:
            print(f"Cannot read target file: {error}", file=sys.stderr)
            return 2
    if not websites:
        print("No websites to check.", file=sys.stderr)
        return 2
    counts = run(websites, args.log, args.verbose)
    return 0 if counts["UP"] == sum(counts.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
