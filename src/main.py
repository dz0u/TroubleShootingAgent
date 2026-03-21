import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest

# Implement anomaly detection using Isolation Forest
def detect_anomalies(data):
    model = IsolationForest(contamination=0.05, random_state=42)
    model.fit(data)
    anomalies = model.predict(data)
    return anomalies

# Detect anomalies
datapath = "./data/syntheticdata.csv"
try:
    df = pd.read_csv(datapath)
    if df.empty:
        print("CSV file is empty")
    else:
        numeric_data = df.select_dtypes(include=[float, int]) # Only numeric columns
        df['anomaly'] = detect_anomalies(numeric_data)

        print(df['anomaly'].value_counts()) # -1 denotes an anomaly
except pd.errors.EmptyDataError:
    print("CSV file is empty")
except FileNotFoundError:
    print("CSV file not found")
