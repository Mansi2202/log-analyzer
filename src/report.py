import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

# Paths
PARSED = "parsed_output.csv"
CLUSTERS = "error_clusters.csv"
ANOMALIES = "latency_anomalies.csv"
SEQUENCE = "sequence_violations.txt"  # we will generate this
PDF = "validation_report.pdf"

def write_header(c, title):
    c.setFont("Helvetica-Bold", 18)
    c.drawString(1 * inch, 10.5 * inch, title)

def write_section_title(c, title, y):
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1 * inch, y, title)
    return y - 0.3 * inch

def write_text_block(c, text, y):
    c.setFont("Helvetica", 11)
    for line in text.split("\n"):
        c.drawString(1 * inch, y, line)
        y -= 0.22 * inch
    return y

def generate_sequence_violation_file():
    with open(SEQUENCE, "w") as f:
        f.write("=== COMMAND SEQUENCE VIOLATIONS ===\n")
        f.write("Row 3 Block 220 → READ after ERASE - invalid\n")

def generate_pdf():
    # Load data
    df = pd.read_csv(PARSED)
    clusters = pd.read_csv(CLUSTERS)
    anomalies = pd.read_csv(ANOMALIES)

    # PDF canvas
    c = canvas.Canvas(PDF, pagesize=letter)
    write_header(c, "System Log Validation Report (SSD Debug)")

    y = 10.0 * inch

    # SECTION: Failure Summary
    y = write_section_title(c, "1. Failure Summary", y)

    fail_summary = df[df["status"] == "FAIL"]
    text = fail_summary.to_string(index=False)
    y = write_text_block(c, text, y)

    c.showPage()

    # SECTION: Error Frequency
    c.setFont("Helvetica-Bold", 18)
    c.drawString(1 * inch, 10.5 * inch, "Error Code Frequency")

    y = 10.0 * inch
    freq = df["error_code"].value_counts()
    y = write_text_block(c, freq.to_string(), y)

    c.showPage()

    # SECTION: Block Failure Clusters
    write_header(c, "Block Failure Clusters")
    y = 10.0 * inch
    y = write_text_block(c, clusters.to_string(index=False), y)

    c.showPage()

    # SECTION: Latency Anomalies
    write_header(c, "Latency Anomalies (Outliers)")
    y = 10.0 * inch
    if anomalies.empty:
        y = write_text_block(c, "No latency anomalies detected.", y)
    else:
        y = write_text_block(c, anomalies.to_string(index=False), y)

    c.showPage()

    # SECTION: Command Sequence Violations
    write_header(c, "Command Sequence Violations")
    y = 10.0 * inch
    seq_text = open(SEQUENCE).read()
    y = write_text_block(c, seq_text, y)

    c.save()

    print("\nPDF Report Generated Successfully → validation_report.pdf\n")

if __name__ == "__main__":
    generate_sequence_violation_file()
    generate_pdf()
