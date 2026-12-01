import joblib
import json
import pandas as pd

from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = PROJECT_DIR / "models"

# Load trained model
model = joblib.load(
    MODEL_DIR / "yield_prediction_model.pkl"
)

# Load feature columns
with open(MODEL_DIR / "yield_feature_columns.json", "r") as f:
    feature_columns = json.load(f)

# Load available categories
with open(MODEL_DIR / "yield_categories.json", "r") as f:
    categories = json.load(f)


def predict_yield(
    country,
    crop,
    year,
    rainfall,
    pesticides,
    temperature
):

    # Create input data
    input_data = pd.DataFrame([{
        "Area": country,
        "Item": crop,
        "Year": year,
        "average_rain_fall_mm_per_year": rainfall,
        "pesticides_tonnes": pesticides,
        "avg_temp": temperature
    }])

    # Encode categorical variables
    input_encoded = pd.get_dummies(
        input_data,
        columns=["Area", "Item"],
        dtype=int
    )

    # Match training features
    input_encoded = input_encoded.reindex(
        columns=feature_columns,
        fill_value=0
    )

    # Make prediction
    prediction = model.predict(input_encoded)[0]

    return prediction