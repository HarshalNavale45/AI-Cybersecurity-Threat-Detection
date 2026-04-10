import joblib
import pandas as pd
from datetime import datetime

def detect_threat(sample_data):
    pipeline = joblib.load("models/pipeline.pkl")

    sample_df = pd.DataFrame([sample_data])
    prediction = pipeline.predict(sample_df)[0]

    timestamp = datetime.now()

    with open("outputs/alerts.log", "a") as f:
        if prediction == 1:
            message = f"{timestamp} | THREAT DETECTED | HIGH\n"
        else:
            message = f"{timestamp} | NORMAL TRAFFIC | LOW\n"
        f.write(message)

    print("\n=== CYBERSECURITY ALERT SYSTEM ===\n")
    print("Timestamp:", timestamp)

    if prediction == 1:
        print("Status: THREAT DETECTED")
        print("Severity: HIGH")
        print("Action: Investigate Immediately")
    else:
        print("Status: NORMAL TRAFFIC")
        print("Severity: LOW")
        print("Action: No Action Required")