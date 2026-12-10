import pandas as pd

from detector import detect_brute_force


def test_detect_brute_force():
    df = pd.DataFrame({
        "time": [10, 20, 30, 40, 50],
        "source_user": ["U100"] * 5,
        "source_computer": ["C100"] * 5,
        "orientation": ["LogOn"] * 5,
        "result": ["Fail"] * 5
    })

    alerts = detect_brute_force(df)

    assert len(alerts) == 1
    assert alerts.iloc[0]["severity"] == "High"


def test_no_alert_for_successful_login():
    df = pd.DataFrame({
        "time": [10, 20, 30, 40, 50],
        "source_user": ["U100"] * 5,
        "source_computer": ["C100"] * 5,
        "orientation": ["LogOn"] * 5,
        "result": ["Success"] * 5
    })

    alerts = detect_brute_force(df)

    assert alerts.empty
