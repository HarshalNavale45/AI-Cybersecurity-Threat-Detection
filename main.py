import pandas as pd
import os
import matplotlib.pyplot as plt
from src.model_training import train_pipeline
from src.evaluate import evaluate_model
from src.predict import detect_threat

# Train model
pipeline, X_test, y_test = train_pipeline("data/dataset.csv")

# Evaluate
evaluate_model(pipeline, X_test, y_test)

# Monitoring simulation
df = pd.read_csv("data/dataset.csv")
df['label'] = df['label'].apply(lambda x: 0 if x == 'normal' else 1)
X_full = df.drop("label", axis=1)

predictions = pipeline.predict(X_full)
df["prediction"] = predictions

normal_count = (df["prediction"] == 0).sum()
threat_count = (df["prediction"] == 1).sum()

print("\n=== CYBERSECURITY MONITORING SUMMARY ===\n")
print(f"Total Traffic Analyzed: {len(df)}")
print(f"Normal Traffic: {normal_count}")
print(f"Threat Traffic: {threat_count}")
print(f"Threat Percentage: {(threat_count/len(df))*100:.2f}%")

os.makedirs("outputs", exist_ok=True)

plt.figure()
plt.bar(["Normal", "Threat"], [normal_count, threat_count])
plt.title("Threat Detection Distribution")
plt.xlabel("Traffic Type")
plt.ylabel("Count")
plt.savefig("outputs/threat_distribution.png")
plt.close()

# Simulate single alert
sample = X_test.iloc[0].to_dict()
detect_threat(sample)