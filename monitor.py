import csv
import json
import sys


def alerts(rows, util_threshold=85, error_threshold=100):
    result = []
    for row in rows:
        problems = []
        if row["status"].lower() != "up":
            problems.append("LINK_DOWN")
        if float(row["utilization_pct"]) > util_threshold:
            problems.append("HIGH_UTILIZATION")
        if int(row["errors"]) > error_threshold:
            problems.append("HIGH_ERRORS")
        if problems:
            result.append({"device": row["device"], "interface": row["interface"], "alerts": problems})
    return result


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python monitor.py samples/interfaces.csv")
    with open(sys.argv[1], newline="", encoding="utf-8") as f:
        print(json.dumps(alerts(csv.DictReader(f)), indent=2))
