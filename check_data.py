import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "marketing_campaign.csv"

if not file_path.exists():
    raise FileNotFoundError(
        "Dataset not found. Run download_dataset.py first."
    )

df = pd.read_csv(file_path, sep=None, engine="python")

print("\nMARKETING CAMPAIGN DATASET INFORMATION")
print("=" * 50)

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nData types:")
print(df.dtypes)