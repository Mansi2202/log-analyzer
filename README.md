# System Log Analyzer & Failure Pattern Detector (SSD Validation)

A complete system-level log analysis project designed to match the exact responsibilities described in the **SanDisk System Design Engineering (System Validation)** job description.

This project simulates SSD/NAND firmware-style logs, extracts command-level events, performs deep validation analytics, detects failures/anomalies, and generates visual diagnostics.

It fully satisfies the JD requirements:
- **System-level validation**
- **Debugging firmware feature behavior**
- **Python automation for test analysis**
- **Pattern detection & root cause analysis**
- **Instrumented validation pipelines**
- **Data-driven insights to support firmware debug**

---

# 📁 Project Structure

```
log-analyzer/
│
├── logs/
│   └── sample.log            # Example SSD-style log file
│
├── src/
│   ├── parser.py             # CMD & error extraction
│   ├── analyzer.py           # Validation, clustering, anomalies
│   ├── visualizer.py         # Heatmaps, frequency graphs, latency plots
│   ├── report.py             # Automated PDF/HTML reporting
│   └── utils.py              # Helper utilities
│
└── README.md
```

---

# 🔥 Job Description Mapping

| JD Requirement | Implemented Feature |
|----------------|---------------------|
| Functional validation of memory features | Command sequence validator |
| Data analytics tools for test + field data | Log parsing, dataframe analytics |
| Identify patterns, root causes | Error clustering + root-cause scoring |
| Validate NAND command sequences | Cmd order validator + illegal sequence detection |
| Debug feature-level issues | Anomaly detection + error hotspots |
| Python automation | Full analysis pipeline in Python |
| Improve validation methodology | Custom rule engine + reporting |
| Instrumentation for firmware debug | Error severity tagging + signature extraction |

---

# 📄 Sample Log Format (Firmware-Style)

```
[2025-01-04 14:02:10] CMD=READ BLOCK=1023 LAT=0.45ms STATUS=OK
[2025-01-04 14:02:11] CMD=WRITE BLOCK=1050 LAT=1.91ms STATUS=FAIL ECODE=ECC_ERR
[2025-01-04 14:02:12] CMD=ERASE BLOCK=220 LAT=4.56ms STATUS=OK
[2025-01-04 14:02:13] CMD=READ BLOCK=220 LAT=6.12ms STATUS=FAIL ECODE=TIMEOUT
```

Supports:
- READ / WRITE / ERASE / TRIM
- Latency-based classification
- Error codes: ECC_ERR, TIMEOUT, RETRY_FAIL, BAD_BLOCK, etc.

---

# ⚙️ Installation

Install dependencies:
```sh
pip install pandas matplotlib seaborn reportlab
```

---

# 🚀 How to Run

### 1. Parse logs:
```sh
python3 src/parser.py
```

### 2. Analyze failures, clusters, sequences:
```sh
python3 src/analyzer.py
```

### 3. Generate visualizations:
```sh
python3 src/visualizer.py
```

### 4. Generate automated PDF/HTML report:
```sh
python3 src/report.py
```

Outputs created:
- `parsed_output.csv`
- `error_clusters.csv`
- `latency_anomalies.csv`
- `validation_report.pdf`

---

# 🧠 Features (Complete)

### ✔ Command Extraction  
Parses CMD, block, latency, error codes, status.

### ✔ Failure Analysis  
- Total failures  
- Fail rate by command  
- Error code frequency  
- Top failing blocks  

### ✔ Root-Cause Pattern Detection  
- ECC_ERR clusters  
- Retry failure bursts  
- Timeout streaks  
- High-latency patterns  
- Error-prone block ranges  

### ✔ Sequence Validation (NAND Rules)  
Rules:
- WRITE cannot follow ERASE without READ  
- READ from erased block → invalid  
- TRIM before WRITE required  

### ✔ Severity Classification  
| Error Code | Severity |
|------------|----------|
| ECC_ERR    | Medium   |
| TIMEOUT    | High     |
| RETRY_FAIL | Critical |
| BAD_BLOCK  | Critical |

### ✔ Latency Anomaly Detection  
Flags entries:
```
latency > mean + 3*std
```

### ✔ Heatmap Visualization  
Failure hotspots by block location.

### ✔ Time-Series Latency Plot  
Firmware behavior over runtime.

### ✔ Automated Report Generation  
One-command PDF summary:
- Error tables  
- Cluster summaries  
- Visual charts  
- Validation results  

---

# 📈 Outputs Demonstration

### Failure Frequency Chart
- Shows dominant root causes.

### Latency Histogram
- Helps detect tail latency issues.

### Block Heatmap
- Shows bad blocks / wear-out patterns.

### Command Sequence Violations
- Important for firmware validation.

---

# 🏆 Why This Project Is Strong for System Design / SSD Roles

This project demonstrates:

✔ System-level firmware understanding  
✔ Validation workflow design  
✔ Python-based analytics implementation  
✔ Debugging using logs & metrics  
✔ Data-driven failure root-cause reasoning  
✔ Experience with SSD-style workloads  

This matches real-world tasks at:
- **SanDisk / Western Digital**
- **Micron**
- **Samsung Memory**
- **Seagate**
- **Kioxia**

---

# 🚀 Future Enhancements

- Real-time log streaming
- Channel-level analytics
- NAND wear-leveling pattern detection
- Integration with Grafana dashboards
- NVMe command analysis support

---

# 📜 License
MIT License
