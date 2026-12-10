# Mini SOC Dashboard

A beginner-friendly Security Operations Center (SOC) monitoring project built with Python, Pandas, Streamlit, and Plotly.

The project analyzes authentication logs from the LANL Authentication Dataset and detects suspicious login activity using rule-based detection.

## Current Features

- Analyze authentication events.
- Identify successful and failed login attempts.
- Detect possible brute-force activity.
- Display security alerts with severity levels.
- Visualize detection results using an interactive dashboard.
- Run unit tests for the detection logic.

## Technology Stack

- Python
- Pandas
- Streamlit
- Plotly
- Pytest

## Project Structure

```text
mini-soc-dashboard/
├── data/
│   ├── raw/
│   └── processed/
├── scripts/
│   ├── analyze_dataset.py
│   ├── check_dataset.py
│   └── run_detection.py
├── tests/
│   └── test_detector.py
├── app.py
├── detector.py
├── requirements.txt
└── README.md
```

## Detection Logic

The current brute-force detection rule identifies groups of failed login events based on:

- Event orientation: LogOn
- Result: Fail
- Minimum failed attempts: 5
- Time window: 300 LANL dataset time units

Detected events are classified as `Possible Brute Force`.

These alerts are candidates for investigation and do not confirm that an actual attack occurred.

## Dataset

This project uses the LANL Authentication Dataset.

Dataset source: https://csr.lanl.gov/data/cyber1/

The raw dataset files are not included in this repository. Users must obtain the dataset separately and place the required files in `data/raw/`.

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd mini-soc-dashboard
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run Detection

```bash
python -m scripts.run_detection
```

## Run Dashboard

```bash
python -m streamlit run app.py
```

## Run Tests

```bash
python -m pytest
```

## Project Status

Version 0.4 – Initial Streamlit Dashboard.

This project is actively being developed as a learning and portfolio project in Cybersecurity.

Future improvements may include login statistics, activity timelines, alert filtering, additional detection rules, and detection validation.