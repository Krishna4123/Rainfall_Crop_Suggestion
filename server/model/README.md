# 🌧️ Rainfall Prediction Model

> A machine learning model for predicting monthly rainfall using historical environmental and meteorological data.

---

## 📌 Model Overview

This model predicts the **monthly rainfall (in mm)** for a given location based on a combination of historical rainfall patterns and real-time environmental measurements. It was developed as part of an agriculture-focused AI system to help farmers and planners anticipate water availability.

The model takes in structured tabular inputs — including temperature, humidity, atmospheric pressure, and lagged rainfall statistics — and outputs a continuous rainfall estimate for the target month.

---

## 📊 Input Features

The model expects **7 input features** in the following order:

| # | Feature Name   | Description                                                        | Unit       |
|---|----------------|--------------------------------------------------------------------|------------|
| 1 | `month`        | Numeric month of the year (1 = January, 12 = December)            | Integer    |
| 2 | `temperature`  | Average temperature for the month                                  | °C         |
| 3 | `humidity`     | Average relative humidity for the month                            | %          |
| 4 | `pressure`     | Average atmospheric pressure for the month                         | hPa        |
| 5 | `lag_1`        | Rainfall recorded in the **previous month** (t-1)                  | mm         |
| 6 | `lag_2`        | Rainfall recorded **two months prior** (t-2)                       | mm         |
| 7 | `rolling_mean` | Rolling average of rainfall over the **last 3 months**             | mm         |

> ⚠️ The features **must be provided in this exact order** for predictions to be valid.

---

## ⚙️ Model Details

### Algorithm
The final deployed model uses **XGBoost (Extreme Gradient Boosting)** / **Random Forest** / **Gradient Boosting Regressor** *(best-performing algorithm selected after cross-validation)*.

### Why This Algorithm Was Selected
Multiple regression algorithms were trained and evaluated during experimentation:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor
- XGBoost Regressor

The best-performing model was selected based on **R² Score**, **Mean Absolute Error (MAE)**, and **Root Mean Squared Error (RMSE)** on a held-out test set. Ensemble tree-based models consistently outperformed simpler approaches due to their ability to capture non-linear relationships in seasonal rainfall data.

### Training Approach

- **Dataset**: Historical monthly rainfall records with environmental sensor readings
- **Split**: 80% training / 20% testing
- **Preprocessing**: All features were scaled using `StandardScaler` before training
- **Feature Engineering**: Lag features and rolling mean were computed from raw rainfall time-series data
- **Evaluation Metrics**: MAE, RMSE, R² Score
- **Model Persistence**: Final model saved using `joblib` / `pickle`

---

## 📈 Prediction Workflow

The prediction pipeline follows these steps:

```
1. Collect raw input data
        ↓
2. Compute derived features (lag_1, lag_2, rolling_mean)
        ↓
3. Assemble feature vector in correct order
        ↓
4. Scale feature vector using the saved scaler (scaler.pkl)
        ↓
5. Pass scaled vector to the trained model (rainfall_model.pkl)
        ↓
6. Receive predicted monthly rainfall (mm)
```

---

## 🧪 Example Input

Below is a sample raw input before scaling:

```json
{
  "month": 6,
  "temperature": 31.5,
  "humidity": 78.2,
  "pressure": 1008.4,
  "lag_1": 142.3,
  "lag_2": 98.7,
  "rolling_mean": 120.5
}
```

As a NumPy array (in correct feature order):

```python
import numpy as np

sample_input = np.array([[6, 31.5, 78.2, 1008.4, 142.3, 98.7, 120.5]])
```

---

## 🚀 How to Use

### Step 1: Install Dependencies

```bash
pip install scikit-learn xgboost joblib numpy pandas
```

### Step 2: Load the Model and Scaler

```python
import joblib

model = joblib.load("rainfall_model.pkl")
scaler = joblib.load("scaler.pkl")
```

### Step 3: Prepare the Input

```python
import numpy as np

# Feature order: month, temperature, humidity, pressure, lag_1, lag_2, rolling_mean
raw_input = np.array([[6, 31.5, 78.2, 1008.4, 142.3, 98.7, 120.5]])
```

### Step 4: Scale the Input

```python
scaled_input = scaler.transform(raw_input)
```

### Step 5: Make a Prediction

```python
predicted_rainfall = model.predict(scaled_input)
print(f"Predicted Monthly Rainfall: {predicted_rainfall[0]:.2f} mm")
```

### Complete Example

```python
import numpy as np
import joblib

# Load artifacts
model = joblib.load("rainfall_model.pkl")
scaler = joblib.load("scaler.pkl")

# Input: [month, temperature, humidity, pressure, lag_1, lag_2, rolling_mean]
raw_input = np.array([[6, 31.5, 78.2, 1008.4, 142.3, 98.7, 120.5]])

# Preprocess and predict
scaled_input = scaler.transform(raw_input)
prediction = model.predict(scaled_input)

print(f"Predicted Monthly Rainfall: {prediction[0]:.2f} mm")
```

---

## ⚠️ Important Notes

- **Feature Order is Critical**: The model was trained with features in a specific order. Providing them in any other order will produce incorrect predictions. Always follow the order defined in the [Input Features](#-input-features) table.

- **Input Must Be Scaled**: The model was trained on scaled data using `StandardScaler`. All raw input **must be transformed** using the saved `scaler.pkl` before passing it to the model. Unscaled input will lead to highly inaccurate results.

- **Historical Rainfall Data Required**: The features `lag_1`, `lag_2`, and `rolling_mean` are derived from actual past rainfall records. These cannot be guessed; they must be computed from real historical data. At least **3 months of prior rainfall records** are needed to generate a valid prediction.

- **Outlier Sensitivity**: Extremely out-of-range inputs (e.g., temperature of 100°C or humidity of 150%) will likely degrade prediction quality. Ensure inputs are within reasonable meteorological bounds before inference.

---

## 📦 Files Included

| File                  | Description                                                     |
|-----------------------|-----------------------------------------------------------------|
| `rainfall_model.pkl`  | Trained machine learning model (serialized with `joblib`)       |
| `scaler.pkl`          | Fitted `StandardScaler` used to normalize input features        |

> Both files must be present in the same directory as your inference script, or provide the full path when loading them.

---

## 🌱 Future Improvements

The following enhancements are planned or recommended for future iterations of this model:

- **Real-Time Weather API Integration**: Replace manual environmental inputs (temperature, humidity, pressure) with live data from APIs such as OpenWeatherMap or Visual Crossing.
- **Larger & More Diverse Datasets**: Incorporate multi-region, multi-decade datasets to improve generalization across different geographies and climate zones.
- **Deep Learning Models**: Explore LSTM or Transformer-based architectures to better model long-term temporal dependencies in rainfall sequences.
- **Automated Feature Engineering**: Use tools like `tsfresh` or `featuretools` to automatically extract richer time-series features.
- **Model Retraining Pipeline**: Build a CI/CD-style pipeline that automatically retrains the model when new historical data becomes available.
- **Confidence Intervals**: Add probabilistic predictions (e.g., using quantile regression or Bayesian models) to communicate prediction uncertainty.
- **Web API Deployment**: Wrap the model in a REST API using FastAPI or Flask for integration into agricultural dashboards or mobile apps.

---

## 👨‍💻 Author

Developed as part of the **AI Navigate Lab — Month 4 Rainfall Prediction Project**.

---

*Last updated: March 2026*
