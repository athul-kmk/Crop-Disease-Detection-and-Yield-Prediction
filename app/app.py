import streamlit as st
import sys
import json
import tempfile
import pandas as pd
from pathlib import Path
from PIL import Image

# ----------------------------------
# PROJECT DIRECTORY
# ----------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

sys.path.append(str(PROJECT_DIR / "src"))


# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Crop Intelligence",
    page_icon="🌱",
    layout="wide"
)


# ----------------------------------
# CUSTOM FRONTEND DESIGN
# ----------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #f4f8f2;
    color: #263d30;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #123c2b;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* Main headings */
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #174d35 !important;
}

/* Main text visibility */
.stMarkdown,
.stMarkdown p,
.stMarkdown span,
.stText,
label {
    color: #263d30;
}

/* Buttons */
.stButton > button {
    background-color: #217a4b;
    color: white !important;
    border-radius: 10px;
    border: none;
    padding: 10px 22px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #145c37;
    color: white !important;
    border: none;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #dce9dc;
}

[data-testid="stMetricValue"],
[data-testid="stMetricLabel"] {
    color: #174d35 !important;
}

/* Image uploader */
[data-testid="stFileUploader"] {
    background-color: white;
    padding: 15px;
    border-radius: 12px;
}

/* Dividers */
hr {
    border-color: #d5e5d5;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------
# SIDEBAR NAVIGATION
# ----------------------------------

st.sidebar.title("🌱 Crop Intelligence")

st.sidebar.write("AI-Powered Agriculture System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Crop Disease Detection",
        "Crop Yield Prediction",
        "Short-Term Rice Yield Forecasting",
        "Agricultural Analytics"
    ]
)


# ----------------------------------
# HOME PAGE
# ----------------------------------

if page == "Home":

    st.title("🌱 Crop Intelligence")

    st.subheader(
        "Crop Disease Detection and Yield Prediction"
    )

    st.write(
        """
        Welcome to Crop Intelligence!

        This application uses Machine Learning and Deep Learning
        to support agricultural decision-making.
        """
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("🌿 Crop Disease Detection")

        st.write(
            """
            Upload a crop leaf image to identify
            possible diseases using Deep Learning.
            """
        )

    with col2:

        st.subheader("🌾 Crop Yield Prediction")

        st.write(
            """
            Estimate annual crop yield using
            historical agricultural data and Machine Learning.
            """
        )

    st.divider()

    st.info(
        "Select a feature from the sidebar to get started."
    )


# ----------------------------------
# CROP DISEASE DETECTION
# ----------------------------------

elif page == "Crop Disease Detection":

    st.title("🌿 Crop Disease Detection")

    st.write(
        "Upload a crop leaf image to identify its disease."
    )

    uploaded_file = st.file_uploader(
        "Upload Leaf Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Uploaded Leaf Image",
            width=350
        )

        if st.button("Detect Disease"):

            try:

                from disease_detection import predict_disease

                with tempfile.NamedTemporaryFile(
                    suffix=".jpg",
                    delete=False
                ) as temp_file:

                    temp_path = temp_file.name
                    image.save(temp_path)

                try:

                    disease, confidence = predict_disease(
                        temp_path
                    )

                finally:

                    Path(temp_path).unlink(
                        missing_ok=True
                    )

                st.success(
                    "Disease Detection Completed!"
                )

                st.subheader("Prediction Result")

                st.write(
                    "**Predicted Disease:**",
                    disease
                )

                st.metric(
                    "Confidence",
                    f"{confidence:.2f}%"
                )

                if confidence < 70:

                    st.warning(
                        "The model is uncertain about this prediction. "
                        "Consider uploading a clearer leaf image."
                    )

                else:

                    st.info(
                        "The model has produced a high-confidence "
                        "prediction. This is not a confirmed "
                        "agricultural diagnosis."
                    )

            except Exception as e:

                st.error(
                    f"Disease detection error: {e}"
                )


# ----------------------------------
# CROP YIELD PREDICTION
# ----------------------------------

elif page == "Crop Yield Prediction":

    st.title("🌾 Crop Yield Prediction")

    st.write(
        "Enter agricultural details to estimate annual crop yield."
    )

    try:

        from yield_prediction import predict_yield

        # Load available countries and crops
        with open(
            PROJECT_DIR / "models" / "yield_categories.json",
            "r"
        ) as f:

            categories = json.load(f)

        st.subheader("Agricultural Information")

        col1, col2 = st.columns(2)

        with col1:

            country = st.selectbox(
                "Select Country",
                categories["Area"]
            )

            crop = st.selectbox(
                "Select Crop",
                categories["Item"]
            )

            year = st.number_input(
                "Year",
                min_value=1990,
                max_value=2013,
                value=2010,
                step=1
            )

        with col2:

            rainfall = st.number_input(
                "Average Annual Rainfall (mm)",
                min_value=0.0,
                value=1000.0
            )

            pesticides = st.number_input(
                "Pesticides Used (tonnes)",
                min_value=0.0,
                value=100.0
            )

            temperature = st.number_input(
                "Average Temperature (°C)",
                min_value=0.0,
                value=20.0
            )

        st.divider()

        if st.button("Predict Crop Yield"):

            prediction = predict_yield(
                country=country,
                crop=crop,
                year=int(year),
                rainfall=rainfall,
                pesticides=pesticides,
                temperature=temperature
            )

            st.success(
                "Yield Prediction Completed!"
            )

            st.subheader("Prediction Result")

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Estimated Yield",
                    f"{prediction / 10:,.2f} kg/ha"
                )

            with col2:

                st.metric(
                    "Estimated Yield",
                    f"{prediction / 10000:,.2f} tonnes/ha"
                )

            st.info(
                """
                This model estimates annual crop yield using
                historical data from 1990–2013.

                It does not currently provide a 1–3 month
                future yield forecast.
                """
            )

    except Exception as e:

        st.error(
            f"Yield prediction error: {e}"
        )
        # ----------------------------------
# SHORT-TERM RICE YIELD FORECASTING
# ----------------------------------

elif page == "Short-Term Rice Yield Forecasting":

    st.title("🌾 Short-Term Rice Yield Forecasting")

    st.write(
        "Estimate Kerala rice yield using historical yield "
        "and seasonal weather information."
    )

    try:

        from short_term_yield_forecasting import predict_short_term_yield

        st.subheader("Agricultural Information")

        col1, col2 = st.columns(2)

        with col1:

            district = st.selectbox(
                "Select District",
                [
                    "Alappuzha",
                    "Ernakulam",
                    "Idukki",
                    "Kannur",
                    "Kasaragod",
                    "Kollam",
                    "Kottayam",
                    "Kozhikode",
                    "Malappuram",
                    "Palakkad",
                    "Pathanamthitta",
                    "Thiruvananthapuram",
                    "Thrissur",
                    "Wayanad"
                ]
            )

            season = st.selectbox(
                "Select Rice Season",
                ["autumn", "winter", "summer"]
            )

            year_yield = st.number_input(
                "Agricultural Year (July–June start year)",
                min_value=1999,
                max_value=2019,
                value=2019,
                step=1
            )

            forecast_lead_months = st.selectbox(
                "Forecast Lead",
                [1, 2, 3],
                format_func=lambda x: f"{x} month(s) before seasonal-window end"
            )

            previous_year_yield = st.number_input(
                "Previous Year's Rice Yield",
                min_value=0.0,
                value=2.0,
                step=0.1
            )

        with col2:

            st.subheader("Seasonal Weather Information")

            season_cumulative_rainfall = st.number_input(
                "Cumulative Rainfall (mm)",
                min_value=0.0,
                value=200.0
            )

            season_average_temperature = st.number_input(
                "Average Temperature (°C)",
                value=27.0
            )

            season_average_max_temperature = st.number_input(
                "Average Maximum Temperature (°C)",
                value=31.0
            )

            season_average_min_temperature = st.number_input(
                "Average Minimum Temperature (°C)",
                value=22.0
            )

            season_average_humidity = st.number_input(
                "Average Humidity (%)",
                min_value=0.0,
                max_value=100.0,
                value=80.0
            )

        st.caption(
            "Enter weather averages and cumulative rainfall observed "
            "up to the selected forecast month, not future weather."
        )

        st.divider()

        if st.button("Forecast Rice Yield"):

            prediction = predict_short_term_yield(
                district=district,
                season=season,
                year_yield=int(year_yield),
                forecast_lead_months=int(forecast_lead_months),
                previous_year_yield=previous_year_yield,
                season_cumulative_rainfall=season_cumulative_rainfall,
                season_average_temperature=season_average_temperature,
                season_average_max_temperature=season_average_max_temperature,
                season_average_min_temperature=season_average_min_temperature,
                season_average_humidity=season_average_humidity,
                project_dir=PROJECT_DIR
            )

            st.success("Rice Yield Forecast Completed!")

            st.subheader("Prediction Result")

            st.metric(
                "Estimated Rice Yield",
                f"{prediction:.4f}"
            )

            st.info(
                "This is an experimental Kerala rice forecasting "
                "model. Its evaluation uses historical data from "
                "1999–2019. Future-year forecasting has not yet "
                "been independently validated."
            )

    except Exception as e:

        st.error(f"Short-term forecasting error: {e}")

# ----------------------------------
# AGRICULTURAL ANALYTICS
# ----------------------------------

elif page == "Agricultural Analytics":

    st.title("📊 Agricultural Analytics")

    st.write(
        "Explore historical crop production and yield patterns."
    )

    DATA_PATH = (
        PROJECT_DIR
        / "dataset"
        / "yield_dataset"
        / "yield_df_cleaned.csv"
    )

    try:

        df = pd.read_csv(DATA_PATH)

        # Convert hg/ha to kg/ha
        df["Yield_kg_ha"] = df["hg/ha_yield"] / 10

        st.subheader("📈 Dataset Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Records", f"{len(df):,}")

        with col2:
            st.metric("Countries", df["Area"].nunique())

        with col3:
            st.metric("Crop Categories", df["Item"].nunique())

        st.divider()

        # Crop-wise average yield
        st.subheader("🌾 Average Yield by Crop")

        crop_yield = (
            df.groupby("Item")["Yield_kg_ha"]
            .mean()
            .sort_values(ascending=False)
        )

        st.bar_chart(crop_yield)

        st.caption(
            "Average yield is measured in kg/ha."
        )

        st.divider()

        # Top 10 countries
        st.subheader("🌍 Top 10 Countries by Average Yield")

        country_yield = (
            df.groupby("Area")["Yield_kg_ha"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
        )

        st.bar_chart(country_yield)

        st.caption(
            "Country averages combine all crop records in the dataset."
        )

        st.divider()

        # Historical yield trend
        st.subheader("📅 Historical Yield Trend")

        yearly_yield = (
            df.groupby("Year")["Yield_kg_ha"]
            .mean()
            .sort_index()
        )

        st.line_chart(yearly_yield)

        st.caption(
            "Average annual yield across the countries and crops "
            "represented in the dataset."
        )

    except Exception as e:

        st.error(f"Analytics error: {e}")
# ----------------------------------
# FOOTER
# ----------------------------------

st.sidebar.divider()

st.sidebar.caption(
    "Crop Intelligence | Machine Learning Project"
)