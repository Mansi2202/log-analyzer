import pandas as pd
from utils import detect_anomalies, validate_sequence

def analyze():
    df = pd.read_csv("parsed_output.csv")

    print("\n=== FAILURE SUMMARY ===")
    failures = df[df["status"] == "FAIL"]
    print(failures[["cmd", "block", "error_code", "severity"]])

    print("\n=== ERROR CODE COUNTS ===")
    print(failures["error_code"].value_counts())

    print("\n=== BLOCK FAILURE CLUSTERS ===")
    block_clusters = failures.groupby("block").size().reset_index(name="fail_count")
    block_clusters.to_csv("error_clusters.csv", index=False)
    print(block_clusters)

    print("\n=== LATENCY ANOMALIES ===")
    anomalies = detect_anomalies(df)
    print(anomalies)

    print("\n=== COMMAND SEQUENCE VIOLATIONS ===")
    violations = validate_sequence(df)
    for v in violations:
        print(f"Row {v[0]} Block {v[1]} → {v[2]}")

    print("\nAnalysis Complete. Generated:")
    print("- error_clusters.csv")
    print("- latency_anomalies.csv")

if __name__ == "__main__":
    analyze()
