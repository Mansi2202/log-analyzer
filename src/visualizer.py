import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def visualize():
    df = pd.read_csv("parsed_output.csv")

    # Latency Histogram
    plt.figure(figsize=(8,5))
    plt.hist(df["latency_ms"], bins=10, color="skyblue")
    plt.title("Latency Distribution")
    plt.xlabel("Latency (ms)")
    plt.ylabel("Count")
    plt.show()

    # Error Code Frequency
    plt.figure(figsize=(8,5))
    df["error_code"].value_counts().plot(kind="bar", color="lightgreen")
    plt.title("Error Code Frequency")
    plt.xlabel("Error Code")
    plt.ylabel("Count")
    plt.show()

    # Block failure heatmap
    failures = df[df["status"]=="FAIL"]
    if len(failures) > 0:
        plt.figure(figsize=(8,5))
        heatmap_data = failures.groupby("block").size().reset_index(name="failures")
        heatmap_data = heatmap_data.pivot_table(index="block", values="failures")
        sns.heatmap(heatmap_data, cmap="Reds")
        plt.title("Block Failure Heatmap")
        plt.show()

if __name__ == "__main__":
    visualize()
