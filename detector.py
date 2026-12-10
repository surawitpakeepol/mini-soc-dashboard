
import pandas as pd


def detect_brute_force(
    df: pd.DataFrame,
    threshold: int = 5,
    window_seconds: int = 300
) -> pd.DataFrame:

    # เลือกเฉพาะ Failed Login ที่เป็น LogOn
    failures = df[
        (df["orientation"] == "LogOn") &
        (df["result"] == "Fail")
    ].copy()

    if failures.empty:
        return pd.DataFrame()

    alerts = []

    # วิเคราะห์แยกตาม User และ Source Computer
    for (user, computer), group in failures.groupby(
        ["source_user", "source_computer"]
    ):
        group = group.sort_values("time")

        times = group["time"].tolist()

        left = 0

        for right in range(len(times)):
            while times[right] - times[left] > window_seconds:
                left += 1

            attempts = right - left + 1

            if attempts >= threshold:
                alerts.append({
                    "source_user": user,
                    "source_computer": computer,
                    "failed_attempts": attempts,
                    "first_seen": times[left],
                    "last_seen": times[right],
                    "severity": "High",
                    "alert_type": "Possible Brute Force"
                })

                # ไม่สร้าง Alert ซ้ำจากกลุ่มเดิมในหน้าต่างเดียวกัน
                break

    return pd.DataFrame(alerts)
