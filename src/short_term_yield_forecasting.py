
import joblib
import json
import pandas as pd
from pathlib import Path


def predict_short_term_yield(
    district,
    season,
    year_yield,
    forecast_lead_months,
    previous_year_yield,
    season_cumulative_rainfall,
    season_average_temperature,
    season_average_max_temperature,
    season_average_min_temperature,
    season_average_humidity,
    project_dir
):
    """
    Predict Kerala rice yield using the trained Random Forest model.
    """

    project_dir = Path(project_dir)

    model_path = project_dir / "models" / "short_term_rice_yield_model.pkl"
    feature_path = project_dir / "models" / "short_term_feature_columns.json"

    # Load trained model
    model = joblib.load(model_path)

    # Load feature columns
    with open(feature_path, "r") as file:
        feature_columns = json.load(file)

    # Prepare input data
    input_data = {
        "district": district,
        "season": season.lower(),
        "year_yield": year_yield,
        "forecast_lead_months": forecast_lead_months,
        "previous_year_yield": previous_year_yield,
        "season_cumulative_rainfall": season_cumulative_rainfall,
        "season_average_temperature": season_average_temperature,
        "season_average_max_temperature": season_average_max_temperature,
        "season_average_min_temperature": season_average_min_temperature,
        "season_average_humidity": season_average_humidity
    }

    # Validate inputs
    if forecast_lead_months not in [1, 2, 3]:
        raise ValueError("Forecast lead must be 1, 2, or 3 months.")

    if season.lower() not in ["autumn", "winter", "summer"]:
        raise ValueError("Invalid Kerala rice season.")

    # Arrange features in the correct order
    input_df = pd.DataFrame([input_data], columns=feature_columns)

    # Predict yield
    prediction = model.predict(input_df)[0]

    return float(prediction)
