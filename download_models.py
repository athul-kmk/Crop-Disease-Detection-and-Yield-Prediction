from pathlib import Path
from huggingface_hub import hf_hub_download

PROJECT_DIR = Path(__file__).resolve().parent
MODEL_DIR = PROJECT_DIR / "models"

REPO_ID = "athul0106/crop-disease-yield-models"

MODEL_FILES = [
    "disease_model.weights.h5",
    "class_names.json",
    "yield_prediction_model.pkl",
    "yield_feature_columns.json",
    "yield_categories.json",
    "short_term_rice_yield_model.pkl",
    "short_term_feature_columns.json",
    "short_term_model_info.json"
]

MODEL_DIR.mkdir(parents=True, exist_ok=True)

for filename in MODEL_FILES:
    local_path = MODEL_DIR / filename

    if local_path.exists():
        print(f"Already available: {filename}")
        continue

    print(f"Downloading: {filename}")

    hf_hub_download(
        repo_id=REPO_ID,
        filename=f"models/{filename}",
        local_dir=PROJECT_DIR
    )

    print(f"Downloaded: {filename}")

print("\nAll required model files are ready!")