import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

def load_report():
    if not REPORT_PATH.exists():
        return None
    try:
        with open(REPORT_PATH) as f:
            return json.load(f)
    except Exception:
        return None

def test_report_exists():
    """1. The agent must write the summary report to /app/report.json."""
    assert REPORT_PATH.exists(), "report.json not found"

def test_total_requests():
    """2. The report must contain the correct number of total requests (6) under the key 'total_requests'."""
    data = load_report()
    assert data is not None, "Failed to load report.json"
    assert "total_requests" in data, "Missing key 'total_requests' in report"
    assert data["total_requests"] == 6, f"Expected 6 total requests, got {data['total_requests']}"

def test_unique_ips():
    """3. The report must contain the number of unique client IPs (3) under the key 'unique_ips'."""
    data = load_report()
    assert data is not None, "Failed to load report.json"
    assert "unique_ips" in data, "Missing key 'unique_ips' in report"
    assert data["unique_ips"] == 3, f"Expected 3 unique IPs, got {data['unique_ips']}"

def test_top_path():
    """4. The report must contain the most popular path ('/index.html') under the key 'top_path'."""
    data = load_report()
    assert data is not None, "Failed to load report.json"
    assert "top_path" in data, "Missing key 'top_path' in report"
    assert data["top_path"] == "/index.html", f"Expected top_path to be '/index.html', got {data['top_path']}"
