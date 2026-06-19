import joblib

quality_model = joblib.load("quality_model.pkl")
energy_model = joblib.load("energy_model.pkl")
health_model = joblib.load("health_model.pkl")

# Example parameters (digital twin input)

params_quality = [[15,5,70,30,8,1200,0.5]]

params_machine = [[70,1.5,40,1200,8,5]]

quality = quality_model.predict(params_quality)
energy = energy_model.predict(params_machine)
health = health_model.predict(params_machine)

print("Predicted Dissolution Rate:",quality[0])
print("Predicted Energy Consumption:",energy[0])
print("Predicted Machine Vibration:",health[0])