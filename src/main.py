import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.tree import DecisionTreeClassifier
from scipy.stats import zscore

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
        numeric_data['anomaly'] = detect_anomalies(numeric_data)
        df['anomaly'] = detect_anomalies(numeric_data)

        # Calculates z-scores to identify anomalous values per column in anomalous rows
        z_scores = numeric_data.apply(zscore)

        # Function to identify anomalous columns per row
        def find_anomalous_columns(row,  threshold=3):
            return [col for col in numeric_data.columns if abs(z_scores.loc[row.name, col]) > threshold]

        # Applies the function to each  anoamlous row
        df["anomalous_columns"] = df.apply(lambda row: find_anomalous_columns(row) if row["anomaly"] == -1 else [], axis=1)

        print(df[df['anomaly'] == -1][['timestamp', 'anomaly', 'anomalous_columns']])
        
except pd.errors.EmptyDataError:
    print("CSV file is empty")
except FileNotFoundError:
    print("CSV file not found")
