import joblib
import os
import numpy as np
import warnings

# Suppress sklearn warnings related to version mismatches
warnings.filterwarnings("ignore", category=UserWarning)

# Adjust paths to match project structure
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "model", "rainfall_model.pkl")
SCALER_PATH = os.path.join(BASE_DIR, "model", "scaler.pkl")

def get_rainfall_prediction(feature_vector):
    """
    Loads the trained model and scaler, scales the input, and returns mm prediction.
    """
    if not os.path.exists(MODEL_PATH) or not os.path.exists(SCALER_PATH):
        raise FileNotFoundError(f"Model or scaler not found in {os.path.join(BASE_DIR, 'model')}. Ensure rainfall_model.pkl and scaler.pkl exist.")
        
    print("[ML MODULE] Loading regression model and Scaler...")
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    
    scaled_input = scaler.transform(feature_vector)
    prediction = model.predict(scaled_input)[0]
    
    # Ensure prediction is non-negative
    prediction = max(0.0, float(prediction))
    print(f"[ML MODULE] Prediction successful. Forecasted monthly rainfall: {prediction:.2f} mm")
    
    return prediction
