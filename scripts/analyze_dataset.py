
import pandas as pd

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

df = pd.read_csv(
    "data/raw/auth.txt.gz",
    compression="gzip",
    header=None,
    names=columns,
    nrows=100000
)

# เลือกเฉพาะเหตุการณ์ LogOn
logins = df[df["orientation"] == "LogOn"].copy()

# แยก Login Success และ Failure
success = logins[logins["result"] == "Success"]
failures = logins[logins["result"] == "Fail"]

print("===== LOGIN ANALYSIS =====")
print(f"Total LogOn events: {len(logins):,}")
print(f"Successful Logins: {len(success):,}")
print(f"Failed Logins: {len(failures):,}")

print("\n===== TOP FAILED LOGIN USERS =====")
print(
    failures["source_user"]
    .value_counts()
    .head(10)
)

print("\n===== TOP FAILED LOGIN SOURCE COMPUTERS =====")
print(
    failures["source_computer"]
    .value_counts()
    .head(10)
)

print("\n===== FAILED LOGIN SAMPLE =====")
print(failures.head(10).to_string(index=False))



# =================================
# STEP 5: REPEATED FAILED LOGINS
# =================================

print("\n===== REPEATED FAILED LOGIN ANALYSIS =====")

# นับจำนวน Failed Login แยกตาม User และ Source Computer
repeated_failures = (
    failures.groupby(
        ["source_user", "source_computer"]
    )
    .agg(
        failed_attempts=("time", "count"),
        first_seen=("time", "min"),
        last_seen=("time", "max")
    )
    .reset_index()
)

# เรียงจากจำนวน Failed Login มากไปน้อย
repeated_failures = repeated_failures.sort_values(
    by="failed_attempts",
    ascending=False
)

# เลือกเฉพาะรายการที่ Failed Login ตั้งแต่ 5 ครั้งขึ้นไป
suspicious_logins = repeated_failures[
    repeated_failures["failed_attempts"] >= 5
]

print(f"Repeated Login Groups: {len(suspicious_logins)}")

print("\n===== SUSPICIOUS LOGIN GROUPS =====")
print(suspicious_logins.to_string(index=False))
