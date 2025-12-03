import re
import pandas as pd
from utils import classify_severity

LOG_PATH = "../logs/sample.log"

def parse_log():
    pattern = r"CMD=(\w+) BLOCK=(\d+) LAT=([\d\.]+)ms STATUS=(\w+)(?: ECODE=(\w+))?"

    rows = []
    with open(LOG_PATH, "r") as f:
        for line in f:
            m = re.search(pattern, line)
            if m:
                row = {
                    "cmd": m.group(1),
                    "block": int(m.group(2)),
                    "latency_ms": float(m.group(3)),
                    "status": m.group(4),
                    "error_code": m.group(5) if m.group(5) else "NONE"
                }
                row["severity"] = classify_severity(row["error_code"])
                rows.append(row)

    df = pd.DataFrame(rows)
    df.to_csv("parsed_output.csv", index=False)
    print("Parsed logs saved to parsed_output.csv")
    return df

if __name__ == "__main__":
    parse_log()
