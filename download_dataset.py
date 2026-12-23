import kagglehub
import shutil
from pathlib import Path

print("Downloading Marketing Campaign dataset...")

path = kagglehub.dataset_download("rodsaldanha/arketing-campaign")

dataset_folder = Path(path)

csv_files = list(dataset_folder.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError("No CSV dataset found.")

source_file = csv_files[0]

project_folder = Path(__file__).resolve().parent
destination = project_folder / "marketing_campaign.csv"

shutil.copy2(source_file, destination)

print("\nDataset downloaded successfully!")
print("Saved to:", destination)