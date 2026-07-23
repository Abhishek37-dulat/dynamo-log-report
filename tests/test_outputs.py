import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    """Load the report the agent was asked to write to /app/report.json."""
    return json.loads(REPORT_PATH.read_text())


def test_report_schema():
    """Success criterion 1: /app/report.json exists and is a single JSON object
    whose keys are exactly total_requests, unique_ips, and top_path."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    report = _load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"expected exactly the keys total_requests, unique_ips, top_path; "
        f"got {sorted(report.keys())}"
    )


def test_total_requests():
    """Success criterion 2: total_requests equals the number of request lines in
    the access log (6 for the bundled log)."""
    report = _load_report()
    assert report["total_requests"] == 6, (
        f"expected total_requests == 6, got {report.get('total_requests')!r}"
    )


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IP
    addresses in the log (3 for the bundled log)."""
    report = _load_report()
    assert report["unique_ips"] == 3, (
        f"expected unique_ips == 3, got {report.get('unique_ips')!r}"
    )


def test_top_path():
    """Success criterion 4: top_path equals the most frequently requested path
    (/index.html for the bundled log)."""
    report = _load_report()
    assert report["top_path"] == "/index.html", (
        f"expected top_path == '/index.html', got {report.get('top_path')!r}"
    )
