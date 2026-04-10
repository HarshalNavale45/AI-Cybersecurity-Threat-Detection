import pandas as pd
import joblib
import os
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from src.data_preprocessing import get_preprocessor

def train_pipeline(filepath):
    df = pd.read_csv(filepath)

    df['label'] = df['label'].apply(lambda x: 0 if x == 'normal' else 1)

    X = df.drop("label", axis=1)
    y = df["label"]

    preprocessor = get_preprocessor(X)

    pipeline = Pipeline(steps=[
        ("preprocessing", preprocessor),
        ("model", RandomForestClassifier(n_estimators=100, random_state=42))
    ])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    pipeline.fit(X_train, y_train)

    os.makedirs("models", exist_ok=True)
    joblib.dump(pipeline, "models/pipeline.pkl")

    return pipeline, X_test, y_test