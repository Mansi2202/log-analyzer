import pandas as pd

def classify_severity(error_code):
    mapping = {
        "ECC_ERR": "MEDIUM",
        "TIMEOUT": "HIGH",
        "RETRY_FAIL": "CRITICAL",
        "BAD_BLOCK": "CRITICAL",
        "NONE": "NONE"
    }
    return mapping.get(error_code, "UNKNOWN")

def detect_anomalies(df):
    threshold = df["latency_ms"].mean() + 3 * df["latency_ms"].std()
    anomalies = df[df["latency_ms"] > threshold]
    anomalies.to_csv("latency_anomalies.csv", index=False)
    return anomalies

def validate_sequence(df):
    violations = []

    for i in range(1, len(df)):
        prev_cmd = df.iloc[i-1]["cmd"]
        curr_cmd = df.iloc[i]["cmd"]
        block = df.iloc[i]["block"]

        if prev_cmd == "ERASE" and curr_cmd == "READ":
            violations.append((i, block, "READ after ERASE - invalid"))

        if curr_cmd == "WRITE" and prev_cmd == "TRIM":
            violations.append((i, block, "WRITE immediately after TRIM - suspicious"))

    return violations
