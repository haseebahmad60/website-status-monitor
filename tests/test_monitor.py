from datetime import timedelta
from types import SimpleNamespace

import pytest
import requests

import monitor


def fake_get(result):
    def get(url, timeout):
        if isinstance(result, Exception):
            raise result
        return SimpleNamespace(status_code=result, elapsed=timedelta(seconds=0.25))

    return get


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("github.com", "https://github.com"),
        (" github.com ", "https://github.com"),
        ("http://localhost:8000", "http://localhost:8000"),
    ],
)
def test_normalize_url(raw, expected):
    assert monitor.normalize_url(raw) == expected


def test_load_websites_skips_blank_lines(tmp_path):
    targets = tmp_path / "web.txt"
    targets.write_text("a.com\n\n  \n b.com \n", encoding="utf-8")
    assert monitor.load_websites(targets) == ["a.com", "b.com"]


@pytest.mark.parametrize(
    ("result", "status"),
    [
        (200, "UP"),
        (503, "ISSUE"),
        (requests.exceptions.Timeout(), "TIMEOUT"),
        (requests.exceptions.ConnectionError(), "DOWN"),
        (requests.exceptions.InvalidURL(), "INVALID URL"),
    ],
)
def test_check_website(monkeypatch, result, status):
    monkeypatch.setattr(monitor.requests, "get", fake_get(result))
    assert monitor.check_website("https://example.com")[0] == status


@pytest.mark.parametrize(("code", "exit_code"), [(200, 0), (500, 1)])
def test_exit_code_and_log(monkeypatch, tmp_path, code, exit_code):
    monkeypatch.setattr(monitor.requests, "get", fake_get(code))
    log = tmp_path / "logs" / "run.log"
    assert monitor.main(["--website", "example.com", "--log", str(log)]) == exit_code
    assert "https://example.com" in log.read_text(encoding="utf-8")


def test_duplicate_targets_are_checked_once(monkeypatch, tmp_path):
    monkeypatch.setattr(monitor.requests, "get", fake_get(200))
    counts = monitor.run(["a.com", "https://a.com"], tmp_path / "run.log")
    assert counts["UP"] == 1


def test_missing_file_returns_2(tmp_path):
    assert monitor.main(["--file", str(tmp_path / "missing.txt")]) == 2
