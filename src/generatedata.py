import pandas as pd
import numpy as np

# Fixed random seed (for debugging)
np.random.seed(42)

# Generates synthetic data (if we are using a large amount of samples, uses existing data if it exists)
datapath = "./data/syntheticdata.csv"
num_samples = 1000
do_generate = True
try:
    df = pd.read_csv(datapath)
    if df.empty:
        print('CSV file is empty')
    else:
        if(num_samples > 5000):
            do_generate = False
except pd.errors.EmptyDataError:
    print('CSV file is empty, generating data')
except FileNotFoundError:
    print('CSV file not found, generating data')

if do_generate:
    data = {
        'timestamp': pd.date_range(start='2025-01-01', periods=num_samples, freq='h'),
        'cpu_usage': np.random.normal(50, 10, num_samples), # % CPU usage (normal RV)
        'memory_usage': np.random.normal(50, 15, num_samples), # % Memory usage
        'network_latency': np.random.normal(100, 20, num_samples), # Network latency (ms)
        'disk_io': np.random.normal(75, 10, num_samples), # disk IO speed in MB/s
        'error_rate': np.random.choice([0, 1], num_samples, p=[0.95, 0.05]) # 5% error rate
        }
    df = pd.DataFrame(data)
    df.to_csv(datapath, na_rep='(missing)')

# Prints first rows
print(df.head())
print(df.info())
