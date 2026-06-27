import json
import re
from collections import Counter
from pathlib import Path

def load_report():
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json was not created"
    return json.loads(report_path.read_text())

def expected_values():
    total = 0
    ips = set()
    paths = Counter()
    req_re = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')
    with Path("/app/access.log").open() as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = req_re.search(line)
            if m:
                paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }

def test_total_requests():
    """Success Criterion 1: report.json contains the correct total_requests value."""
    report = load_report()
    assert report["total_requests"] == expected_values()["total_requests"]

def test_unique_ips():
    """Success Criterion 2: report.json contains the correct unique_ips value."""
    report = load_report()
    assert report["unique_ips"] == expected_values()["unique_ips"]

def test_top_path():
    """Success Criterion 3: report.json contains the correct top_path value."""
    report = load_report()
    assert report["top_path"] == expected_values()["top_path"]