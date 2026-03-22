import serial
import pickle
import numpy as np

# Load AI model
model = pickle.load(open("soil_model.pkl", "rb"))

# Arduino COM port
arduino = serial.Serial('COM9',9600)

while True:

    data = arduino.readline().decode().strip()

    print("Sensor Data:", data)

    if "Moisture" in data:

        parts = data.split(",")

        moisture = int(parts[0].split(":")[1])
        ph_raw = int(parts[1].split(":")[1])

        # convert pH analog → real pH
        ph = ph_raw * 14 / 1023

        print("Moisture:", moisture)
        print("pH:", ph)

        import pandas as pd

        features = pd.DataFrame([[ph, moisture]], columns=["ph", "moisture"])
        prediction = model.predict(features)

        print("🌾 Recommended Crop:", prediction[0])
        print("--------------------------------")