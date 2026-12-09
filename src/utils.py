import pandas as pd
import os

def load_data(path="data/raw/credit_data.csv"):
    if os.path.exists(path):
        return pd.read_csv(path)
    return None
