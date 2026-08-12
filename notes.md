# Website Status Monitor: Learning Notes

## Concepts learned

### HTTP checks with `requests`

`requests.get(url, timeout=...)` sends the check and prevents the program from waiting forever. The response provides the status code and elapsed time; request exceptions distinguish connection failures, timeouts, and invalid URLs.

### Input normalization

Targets may be typed as `github.com` instead of a complete URL. Adding `https://` when a scheme is missing makes the CLI more convenient while keeping the request input explicit.

### Command-line configuration

`argparse` allows the same program to work in several modes without changing source code:

- `--website` checks one target.
- `--file` selects a target list.
- `--log` selects the output log.
- `--verbose` shows more per-request detail.

### Paths and generated output

`pathlib.Path` keeps default files relative to the project. Logs are opened in append mode so earlier runs are preserved. Runtime logs do not belong in version control, so the repository keeps only the example target list.

### Exit codes

An exit code of `0` means the command completed successfully. A non-zero code lets another script or scheduler detect failures without parsing every output line.

## Design decisions

- Keep default values in `config.py` instead of scattering them through the monitor.
- Split argument parsing, input loading, URL checks, logging, and summaries into separate functions.
- Continue checking the remaining targets when one request fails.
- Provide both a concise default mode and a verbose diagnostic mode.

## Problems encountered

- Blank lines in a target file can lead to invalid requests; stripping and skipping them avoids that failure.
- Network calls fail for several reasons, so one broad `DOWN` result is less useful than classifying timeouts, connection failures, invalid URLs, and server responses.
- Relative paths can depend on the current terminal directory; project-relative defaults are easier to understand.

## Debugging lessons

- Test valid, invalid, unreachable, and slow targets separately.
- Print the normalized URL while debugging input problems.
- Use short timeouts during development so failures do not stall the entire target list.
- Check the process exit code when verifying automation behavior.

## Key takeaways

- Network automation must expect partial failure.
- A useful CLI exposes configuration without requiring source edits.
- Logs need timestamps and context to be useful later.
- Small functions make request and parsing behavior easier to test when an automated suite is added.

