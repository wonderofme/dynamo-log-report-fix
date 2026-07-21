#!/usr/bin/env python3
"""Oracle: parse /app/access.log and write /app/report.json."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")
REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')


def main() -> None:
    ips: set[str] = set()
    paths: Counter[str] = Counter()
    total = 0

    for raw in LOG_PATH.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        match = REQUEST_RE.search(line)
        if match:
            paths[match.group(1)] += 1

    report = {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }
    REPORT_PATH.write_text(json.dumps(report), encoding="utf-8")
    print(f"wrote {REPORT_PATH}")


if __name__ == "__main__":
    main()
