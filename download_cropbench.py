from pathlib import Path
from huggingface_hub import snapshot_download

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent

# Dataset download location
DATASET_DIR = PROJECT_DIR / "dataset" / "india_forecasting" / "CropBench"

DATASET_DIR.mkdir(parents=True, exist_ok=True)

print("Starting CropBench dataset download...")

download_path = snapshot_download(
    repo_id="judicialmind/CropBench",
    repo_type="dataset",
    local_dir=str(DATASET_DIR),
    allow_patterns=[
        "series/series.parquet",
        "series/covariates.parquet",
        "panel/panel.parquet",
        "README.md",
        "LICENSE"
    ]
)

print("\nDataset downloaded successfully!")
print("Location:", download_path)