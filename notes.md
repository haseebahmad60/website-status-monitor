# Notes: Website Status Monitor (Day 2)

This folder contains the project files for **Day 2: Website Status Monitor**.

## Folder Structure
* `week1/`
  * `day1/` — Day 1 exercises
  * `day2/` — Website Status Monitor (This folder)
    * `monitor.py` — The core script containing our monitor code
    * `web.txt` — The file storing list of website URLs to monitor
    * `monitor_log.txt` — Log file where test results are appended
    * `notes.md` — This summary notes file

---

## 1. Built-in Functions & Methods Used
In this project, we leveraged several built-in Python and standard library tools:

* **`splitlines()`**:
  * **What it does:** Splits a single string into a list of strings at every newline (`\n`).
  * **Usage:** `content.splitlines()` turned our text file content into a clean list of URLs.
* **`strip()`**:
  * **What it does:** Removes leading and trailing whitespace (spaces, tabs, newlines) from a string.
  * **Usage:** `website.strip()` was used to check and skip empty/blank lines.
* **`round(number, ndigits)`**:
  * **What it does:** Rounds a float to a specified number of decimal places.
  * **Usage:** `round(response.elapsed.total_seconds(), 2)` rounded response time to 2 decimal places.
* **`datetime.now()`**:
  * **What it does:** Returns the current local date and time.
  * **Usage:** `datetime.now().strftime("%Y-%m-%d %H:%M:%S")` formatted the timestamp for our runs.
* **`open(file, mode)`**:
  * **What it does:** Opens a file. We used mode `'a'` (append) so that we keep writing new data without erasing old logs.

---

## 2. Key Libraries
* **`pathlib.Path`**:
  * Provides a modern object-oriented way to handle file paths. Using `Path(__file__).parent / "web.txt"` ensures the script always finds files relative to its own folder structure.
* **`requests`**:
  * Used to send HTTP requests to web servers.
  * We used `requests.get(url, timeout=5)` to fetch site statuses.

---

## 3. Important Concepts Learned
### Exception Handling (`try` / `except`)
We used `try` and `except` to catch network issues:
* When a website doesn't exist (like `https://thiswebsitedoesnotexist12345.com`), Python throws a network error.
* Catching `requests.RequestException` stops the program from crashing and allows us to mark the website as `DOWN` instead.

### Optimization (Open Expensive Resources Once)
* We used `'a'` (append) instead of `'w'` (write). 
* `'a'` appends the text to the end of the file, preserving all previous logs.
* Opening and closing a file inside a loop is slow. Opening it once before the loop using `with open(...)` and keeping it open is the professional, efficient way to scale.

---

## 4. Day 3: Making It Professional - Refactoring & Timing

### Why Functions are Useful
* **Single Responsibility Principle:** Dividing code into smaller functions (like `check_website(url)` and `load_websites()`) makes the code easier to read, debug, and test. If the status check logic changes (e.g., adding timeouts or user agents), we only modify `check_website`, leaving the orchestrating code untouched.
* **Reusability:** Functions can be reused across different parts of the application or imported into other scripts.

### What `response.elapsed` Provides
* `response.elapsed` returns a `datetime.timedelta` object representing the time elapsed between sending the request and receiving the response headers.
* Calling `response.elapsed.total_seconds()` converts this duration to a floating-point number of seconds, allowing us to measure response times and identify slow websites.

### Why Log Files Should Include Timestamps
* Without timestamps, log data lacks context. Timestamps allow developers and system administrators to correlate network issues or site downtime with specific events, system updates, or periods of high traffic.

### Why Descriptive Variable Names Matter
* Code is read far more often than it is written. Clear names like `response_time` and `website` make the script self-documenting, reducing the cognitive load on future developers (or yourself in a few months).

### Why Ignoring Blank Lines is Robust
* Input configuration files like `web.txt` are often edited manually by users who might accidentally leave blank lines or trailing whitespace. Skipping blank lines with `.strip()` prevents our script from crashing or sending invalid network requests.

---

## 5. Day 4: Configuration & Professional Reports

### Why Configuration Files are Useful
* **Centralization:** Keeping settings like `TIMEOUT` and path constants in a separate `config.py` file allows users to customize the behavior of the program without editing the core logic in `monitor.py`.
* **Environment Switching:** It makes it trivial to swap configuration files for different environments (e.g., development, testing, staging, production) by pointing to different configuration modules.

### What Constants Are
* Constants are variables whose values should not change during the execution of a program. By convention, they are named in `ALL_CAPS`.
* Using constants instead of hardcoded values ("magic numbers") makes the code self-documenting and easier to modify. For example, changing `config.TIMEOUT` in one place updates it across all request calls.

### Why Summary Statistics Help Users
* When monitoring tens or hundreds of servers, reading a line-by-line detailed log is tedious. A summary showing the total checked, total UP, and total DOWN counts lets DevOps engineers immediately understand the overall status of their system at a glance.

### Why Small Functions are Easy to Maintain
* **Isolation of Bugs:** If a bug occurs, it's much easier to trace inside a 10-line function with a clear input and output than a 100-line monolithic script.
* **Testability:** Small functions can be unit-tested individually with mock arguments to guarantee correctness.

### Future Improvement Idea
* **Optional CLI Arguments:** Integrate `argparse` to allow overriding the config paths (like using a custom websites file) and settings via command-line arguments directly when running the script. (Implemented!)

---

## 6. Day 5: Command-Line Arguments & Flexible Monitoring

### What is `argparse`?
* `argparse` is a built-in Python module used to create user-friendly command-line interfaces. It automatically parses options/flags, positional arguments, and generates help and usage messages (like `--help`).

### Positional vs. Optional Arguments
* **Positional Arguments:** Required arguments that must be supplied in a specific order without a prefix (e.g., `git clone [url]`).
* **Optional Arguments:** Flags or prefixed arguments that modify how the script runs, which are not strictly required (e.g., `--verbose`, `--file websites.txt`). They can be omitted, and we can define default values for them.

### Default Values
* Default values specify what fallback setting to use if the user doesn't pass a particular command-line argument. This ensures backward compatibility so that the program runs automatically even if the user runs it without any arguments.

### Why Command-Line Tools are Useful
* They allow users to change the behavior of the program dynamically (like choosing a different input file or enabling verbose logs) without editing the source code. This makes the tool flexible, reusable, and easily integrable into automation scripts/pipelines.

### Difficulties Today
* Correctly mapping parsed arguments to functions (like passing `args.file` to `load_websites` and `args.log` to `log_result`), ensuring safety checks are done before reading files, and preventing tracebacks for missing files.

---

## 7. Day 6: Final Polish & Portfolio Preparation

### Why Project Structure Matters
A clean, consistent project structure allows external developers, users, or recruiters to navigate the codebase instantly. Grouping related scripts, configurations, documentation, and dependencies reduces friction, establishes trust, and reflects a professional development standard.

### Purpose of `requirements.txt`
The `requirements.txt` file specifies the exact external dependencies needed to run the project. This enables reproducible environments, allowing anyone to install the necessary packages using `pip install -r requirements.txt` without guessing or encountering import errors.

### What Exit Codes Are
Exit codes are integer values returned by a process to its parent shell upon completion. By convention:
* `0` indicates success.
* Non-zero codes (like `1` or `2`) communicate specific failures (e.g., missing files, syntax issues, or network downtime), allowing automated scripts, CRON managers, and CI/CD pipelines to respond dynamically.

### What Makes a Good README
A strong README acts as the entry point to a project. It must clearly outline:
1. **Core Purpose**: What the tool does and why it was built.
2. **Setup Instructions**: Quick steps for installation and dependencies.
3. **Usage Reference**: Concrete command examples with parameters.
4. **Visual Previews/Output**: Examples of what the tool produces.
5. **Project Layout & Future Enhancements**: Architecture overview and roadmaps.

### Three Things Improved During this Week
1. **Command Line Argument Parsing**: Implemented dynamic configuration options using `argparse` for robust options like `--file`, `--verbose`, `--website`, and `--log`.
2. **Advanced Error Handling**: Eliminated crashes by classifying exceptions into clean buckets (Connection errors, Timeouts, Invalid URLs) instead of allowing raw Python backtraces.
3. **Clean Code & Modularity**: Refactored the core check loop from a monolithic script into single-responsibility functions, and centralized configs in `config.py`.


