# 🌱 Crop Disease Detection and Yield Prediction

### An AI-Powered Agricultural Intelligence System Using Machine Learning and Deep Learning

## 📌 Project Overview

Crop Disease Detection and Yield Prediction is a Data Science and Machine Learning project designed to support agricultural decision-making through intelligent technologies.

The system combines Deep Learning and Machine Learning to identify plant diseases, estimate crop yields, analyse agricultural trends, and experiment with short-term rice yield forecasting.

The application is developed using Python and Streamlit and provides an interactive interface for users.

## 🎯 Project Objectives

- Detect plant diseases using crop leaf images.
- Classify healthy and diseased plants.
- Estimate agricultural yield using historical data.
- Analyse crop production and yield patterns.
- Develop an India-focused annual yield forecasting experiment.
- Develop a Kerala-focused short-term rice yield forecasting prototype.
- Build a user-friendly agricultural web application.

## 🚀 Main Project Modules

### 1. Crop Disease Detection

This module identifies plant diseases by analysing uploaded leaf images using a Deep Learning model.

**Technologies:**
- Python
- TensorFlow and Keras
- MobileNetV2
- NumPy
- Pillow

**Dataset:**
- New Plant Diseases Dataset (PlantVillage-style).
- 38 plant disease and healthy classes.
- 87,841 cleaned images.

**Model Performance:**
- Validation Accuracy: 95.55%
- Validation Loss: 0.1366

**Process:**
1. Collect plant leaf images.
2. Clean and preprocess the dataset.
3. Resize images to 224 × 224 pixels.
4. Train the MobileNetV2 model.
5. Evaluate model performance.
6. Predict the disease class from an uploaded image.

### 2. Historical Crop Yield Prediction

This module estimates agricultural yield using historical agricultural data and Machine Learning.

**Dataset Information:**
- 101 countries.
- 10 crop categories.
- 25,932 records.
- Historical period: 1990–2013.

**Machine Learning Algorithms:**
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor

**Best Model:** Random Forest Regressor

**Model Performance:**
- R² Score: 0.9541
- MAE: 10,465 hg/ha
- RMSE: 20,415 hg/ha

**Process:**
1. Collect agricultural data.
2. Clean and preprocess the dataset.
3. Perform Exploratory Data Analysis.
4. Train multiple regression models.
5. Compare model performance.
6. Use the selected model to estimate crop yield.

### 3. Agricultural Analytics Dashboard

This module provides visual insights into historical agricultural data.

**Dashboard Features:**
- Dataset overview.
- Total agricultural records.
- Number of countries.
- Number of crop categories.
- Average yield by crop.
- Top 10 countries by average yield.
- Historical yield trends.

The dashboard helps users explore agricultural patterns through interactive visualizations.

### 4. India-Focused Annual Yield Forecasting

This experimental module explores agricultural yield forecasting using the CropBench dataset.

**Dataset Coverage:**
- 35 states.
- 820 districts.
- 54 crops.
- 12,840 agricultural time series.
- Historical period: 1997–2019.

**Models and Methods:**
- Historical three-year average baseline.
- Random Forest Regressor.
- Extra Trees Regressor.

**Evaluation:**
- Rolling-origin evaluation.
- Historical forecast testing from 2015–2019.
- MAE, RMSE, R² and benchmark-specific probabilistic metrics.

**Best Experimental Machine Learning Model:**
Extra Trees achieved the best sWQL among the tested models.

This is an annual agricultural forecasting experiment, not a real-time monthly forecasting system.

### 5. Short-Term Kerala Rice Yield Forecasting

This experimental module estimates Kerala rice yield using historical yield and seasonal weather information.

It explores predictions at three forecast lead times:

- 1 month before the seasonal-window end.
- 2 months before the seasonal-window end.
- 3 months before the seasonal-window end.

**Dataset Information:**
- 14 Kerala districts.
- Rice crop.
- Autumn, winter and summer seasons.
- Historical yield records and NASA POWER monthly weather data.

**Input Features:**
- District.
- Agricultural season and year.
- Previous year's rice yield.
- Cumulative seasonal rainfall.
- Average temperature.
- Average maximum temperature.
- Average minimum temperature.
- Average humidity.
- Forecast lead.

**Algorithm:** Random Forest Regressor.

**Testing Performance (2015–2018):**
- MAE: 0.3519
- RMSE: 0.5330
- R² Score: 0.4936

**Reserved 2019 Evaluation:**
- MAE: 0.2962
- RMSE: 0.3547
- R² Score: 0.5906

The model was compared against a previous-year yield baseline.

**Important Limitation:**

This is an experimental Kerala rice forecasting prototype. Its forecast calendar uses the end of the seasonal window as the reference point, not verified district-specific harvest dates. Weather inputs in the current application are entered manually. It has not yet been validated for real-time 2026 forecasting.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Development Environment | VS Code, Jupyter Notebook |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Deep Learning | TensorFlow, Keras |
| Image Processing | Pillow, OpenCV |
| Model Storage | Joblib |
| Data Storage | CSV, Parquet |
| Web Application | Streamlit |
| Weather Data | NASA POWER |

## 📂 Project Structure

```text
Crop_Disease_Detection_Project/
│
├── dataset/
│   ├── disease_dataset/
│   ├── cleaned_disease_dataset/
│   ├── yield_dataset/
│   ├── india_forecasting/
│   │   └── CropBench/
│   └── short_term_forecasting/
│       └── cleaned/
│
├── notebooks/
│   ├── 01_Data_Exploration.ipynb
│   ├── 02_Data_Preprocessing.ipynb
│   ├── 03_Disease_Detection.ipynb
│   ├── 04_Yield_Prediction.ipynb
│   ├── 05_India_Yield_Forecasting.ipynb
│   └── 06_Short_Term_Yield_Forecasting.ipynb
│
├── models/
│   ├── disease_model.weights.h5
│   ├── class_names.json
│   ├── yield_prediction_model.pkl
│   ├── yield_feature_columns.json
│   ├── short_term_rice_yield_model.pkl
│   ├── short_term_feature_columns.json
│   └── short_term_model_info.json
│
├── src/
│   ├── disease_detection.py
│   ├── yield_prediction.py
│   └── short_term_yield_forecasting.py
│
├── app/
│   └── app.py
│
├── reports/
│   └── short_term_forecasting/
│
├── requirements.txt
├── download_cropbench.py
└── README.md
```

*Note: Large datasets and model files may not be included in a GitHub repository. Their download instructions should be provided separately.*

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-repository-link>
```

### Step 2: Navigate to the Project Folder

```bash
cd Crop_Disease_Detection_Project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
streamlit run app/app.py
```

The application will open in your browser.

## 📊 Model Evaluation Metrics

**Disease Detection:**
- Accuracy
- Precision
- Recall
- F1-Score
- Validation Loss

**Historical Yield Prediction:**
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

**Short-Term Yield Forecasting:**
- MAE
- RMSE
- R² Score
- Comparison with a previous-year yield baseline

## ⚠️ Limitations

- Disease predictions depend on image quality and the training dataset.
- The disease model may not recognize diseases outside its trained classes.
- Historical yield predictions are estimates, not guaranteed actual yields.
- The India-focused forecasting experiment uses historical data ending in 2019.
- The short-term Kerala rice forecasting model is experimental.
- Current short-term forecasting inputs are entered manually.
- Real-time 2026 forecasting has not yet been implemented or validated.

## 🔮 Future Improvements

- Integrate updated agricultural datasets.
- Add automatic real-time weather data collection.
- Extend rice yield forecasting to more districts and crops.
- Improve short-term forecasting using recent agricultural data.
- Add multilingual support for farmers.
- Develop a mobile-friendly application.
- Improve model performance through additional validation and experimentation.

## Download Trained Models

The trained model files are hosted separately on Hugging Face to keep this GitHub repository lightweight.

**Model repository:**  
https://huggingface.co/athul0106/crop-disease-yield-models

### Download Instructions

After cloning this repository, follow these steps:

1. Install the project dependencies:

```bash
pip install -r requirements.txt
```

2. Download the trained models:

```bash
python download_models.py
```

The downloader automatically retrieves any missing model files and saves them in the `models/` directory.

### Run the Application

```bash
streamlit run app/app.py
```

## 👨‍💻 Author

**Athul Krishna**

Data Science | Machine Learning | Deep Learning

**Project Domain:** Data Science and Artificial Intelligence

---

⭐ If you find this project interesting, consider giving this repository a star!