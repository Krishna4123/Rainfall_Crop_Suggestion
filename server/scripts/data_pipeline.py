import numpy as np
import random
import datetime

def fetch_weather_api():
    """
    Mocks a weather API call. 
    In a real scenario, this would call Open-Meteo or OpenWeatherMap.
    """
    current_month = datetime.datetime.now().month
    
    # Mocking realistic Indian climate data
    temp = round(random.uniform(25.0, 35.0), 1)
    humidity = round(random.uniform(60.0, 90.0), 1)
    pressure = round(random.uniform(1000.0, 1015.0), 1)
    
    return current_month, temp, humidity, pressure

def engineer_features():
    """
    Calculates historical features over the last 3 months.
    In a real scenario, this queries a historical database.
    """
    # Mocking past rainfall in mm
    lag_1 = round(random.uniform(50.0, 200.0), 1)
    lag_2 = round(random.uniform(50.0, 200.0), 1)
    rolling_mean = round((lag_1 + lag_2 + random.uniform(50.0, 200.0)) / 3, 1)
    
    return lag_1, lag_2, rolling_mean

def get_ml_input_vector():
    month, temp, humidity, pressure = fetch_weather_api()
    lag_1, lag_2, rolling_mean = engineer_features()
    
    print(f"[DATA PIPELINE] Fetched meteorological data: Temp={temp}°C, Hum={humidity}%, Pressure={pressure}hPa")
    print(f"[DATA PIPELINE] Engineered features: lag_1={lag_1}mm, lag_2={lag_2}mm, rolling_mean={rolling_mean}mm")
    
    # Feature order: month, temperature, humidity, pressure, lag_1, lag_2, rolling_mean
    return np.array([[month, temp, humidity, pressure, lag_1, lag_2, rolling_mean]])
