import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor

# -----------------------------
# LOAD DATASETS
# -----------------------------

process_data = pd.read_excel("process_data.xlsx")
production_data = pd.read_excel("production_data.xlsx")

print(production_data.columns)

# -----------------------------
# ENERGY MODEL
# -----------------------------

energy_features = [
    "Temperature_C",
    "Pressure_Bar",
    "Humidity_Percent",
    "Motor_Speed_RPM",
    "Compression_Force_kN",
    "Flow_Rate_LPM"
]

X_energy = process_data[energy_features]
y_energy = process_data["Power_Consumption_kW"]

energy_model = RandomForestRegressor()
energy_model.fit(X_energy, y_energy)

# -----------------------------
# MACHINE HEALTH MODEL
# -----------------------------

y_health = process_data["Vibration_mm_s"]

health_model = RandomForestRegressor()
health_model.fit(X_energy, y_health)

# -----------------------------
# QUALITY MODEL
# -----------------------------

quality_features = [
    "Granulation_Time",
    "Binder_Amount",
    "Drying_Temp",
    "Drying_Time",
    "Compression_Force",
    "Machine_Speed",
    "Moisture_Content",
    "Tablet_Weight",
    "Hardness"
]

X_quality = production_data[quality_features]
y_quality = production_data["Dissolution_Rate"]

quality_model = RandomForestRegressor()
quality_model.fit(X_quality, y_quality)

# -----------------------------
# SAVE MODELS
# -----------------------------

joblib.dump(energy_model, "energy_model.pkl")
joblib.dump(health_model, "health_model.pkl")
joblib.dump(quality_model, "quality_model.pkl")

print("Models trained successfully")