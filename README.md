🛡️ AI-Powered Cybersecurity Threat Detection System

📌 Project Overview
This project implements a Machine Learning–based Cybersecurity Threat Detection System that classifies network traffic as Normal or Threat using the NSL-KDD dataset.
The system performs data preprocessing, model training, evaluation, and real-time alert simulation.

🚀 Features
Data preprocessing with categorical encoding
ML model training using Scikit-Learn
Pipeline-based model saving (pipeline.pkl)
Confusion Matrix visualization
Threat distribution graph
Real-time Cybersecurity Alert System
Severity-based threat classification
Log file generation (alerts.log)

🧠 Tech Stack
Python 3.x
Pandas
NumPy
Scikit-Learn
Matplotlib
Joblib


📂 Project Structure

AI-Cybersecurity-Threat-Detection/
│
├── assets/
│   ├── confusion_matrix.png
│   ├── threat_distribution.png
│   └── alert_system.png
│
├── data/
│   └── dataset.csv
│
├── models/
│   └── pipeline.pkl
│
├── outputs/
│   ├── confusion_matrix.png
│   ├── threat_distribution.png
│   └── alerts.log
│
├── src/
│   ├── data_preprocessing.py
│   ├── model_training.py
│   ├── evaluate.py
│   └── predict.py
│
├── main.py
├── requirements.txt
└── README.md

📊 Model Performance
Accuracy: ~99%
Precision & Recall balanced
Confusion matrix generated for evaluation
Threat detection severity classification implemented


## 📈 Visual Outputs

### 🔹 Confusion Matrix

![Confusion Matrix](assets/confusion_matrix.png)

### 🔹 Threat Distribution

![Threat Distribution](assets/threat_distribution.png)

### 🔹 Cybersecurity Alert System

![Alert System](assets/alert_system.png)

📌 Dataset
NSL-KDD Dataset
Preprocessed for machine learning pipeline

🔐 Real-World Application
This project simulates how intrusion detection systems (IDS) classify and flag malicious network traffic in real-world cybersecurity environments.

👨‍💻 Author
Harshal Navale
