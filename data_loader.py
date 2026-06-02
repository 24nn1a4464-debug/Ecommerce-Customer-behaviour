import pandas as pd

def load_data():
    data = pd.read_csv("customers.csv")
    return data