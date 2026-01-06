# Mini SOC Log Analyser 🛡️

A Python-based mini Security Operations Center (SOC) log analyser that parses authentication logs and generates structured reports in multiple formats.

This project is designed as a **portfolio-ready cybersecurity project** to demonstrate log parsing, defensive programming, and report generation.

---

## 🚀 Features

- Parses raw authentication log files
- Extracts key security fields:
  - Timestamp
  - Log level (INFO / ERROR / WARNING)
  - Username (when available)
  - IP address (when available)
- Generates reports in three formats:
  - **TXT** – human-readable
  - **CSV** – spreadsheet / SIEM-friendly
  - **JSON** – machine-readable for automation

---

## 📁 Project Structure

```
mini-soc-log-analyser-python/
├── data/
│   └── auth.log
├── src/
│   ├── main.py
│   ├── parser.py
│   ├── reporter.py
│   └── utils.py
├── output/
│   ├── report.txt
│   ├── report.csv
│   └── report.json
├── .gitignore
└── README.md
```



---

## 🛠 Requirements

- Python **3.8+**
- No external libraries required (Python standard library only)

---

## ▶️ How to Run

Clone the repository and run the program from the project root:

```bash
git clone https://github.com/Ehsanassdi/mini-soc-log-analyser.git
cd mini-soc-log-analyser
python src/main.py






Output:

After running the program, reports will be generated automatically in the output/ directory:
report.txt – easy-to-read SOC-style report
report.csv – tabular format for analysis tools
report.json – structured data for automation or APIs


Example Use Cases:

SOC analyst practice
Learning log parsing and defensive coding
Security monitoring fundamentals
Python portfolio project for cybersecurity roles


Technical Highlights:

Defensive parsing (handles missing fields safely)

Clean separation of concerns:
    main.py → controller
    parser.py → log parsing logic
    reporter.py → report generation
    utils.py → helper utilities

Industry-style project structure
Beginner-friendly but realistic SOC workflow


👤 Author

Ehsan Assadi
MSc Artificial Intelligence | BSc Cybersecurity
London, UK

GitHub: https://github.com/Ehsanassdi
LinkedIn: https://www.linkedin.com/in/ehsan-assadi-302091227/
