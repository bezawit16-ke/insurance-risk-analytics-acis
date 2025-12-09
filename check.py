import pandas as pd
print("Loading data...")
df = pd.read_csv("data/raw/insurance_data.csv")
print(f"✅ Success! Data has {df.shape[0]} rows and {df.shape[1]} columns")
print("\nFirst few columns:")
print(df.columns[:10].tolist())