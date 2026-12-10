
import pandas as pd

from detector import detect_brute_force

# LANL Authentication columns
columns = [
    "time",
    "source_user",
    "destination_user",
    "source_computer",
    "destination_computer",
    "auth_type",
    "logon_type",
    "orientation",
    "result"
]

# อ่านข้อมูล 100,000 records
print("Loading LANL dataset...")

df = pd.read_csv(
    "data/raw/auth.txt.gz",
    compression="gzip",
    header=None,
    names=columns,
    nrows=100000
)

print(f"Loaded {len(df):,} records")

# ตรวจจับ Brute Force
print("\nRunning Brute Force Detection...")

alerts = detect_brute_force(
    df,
    threshold=5,
    window_seconds=300
)

# แสดงผล
print("\n===== DETECTION RESULTS =====")
print(f"Total Alerts: {len(alerts)}")

if not alerts.empty:
    print("\n===== ALERT DETAILS =====")
    print(alerts.to_string(index=False))

    # บันทึกผลลัพธ์
    alerts.to_csv(
        "data/processed/brute_force_alerts.csv",
        index=False
    )

    print("\nAlerts saved to data/processed/brute_force_alerts.csv")
else:
    print("No suspicious login activity detected.")
