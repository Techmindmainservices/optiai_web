import platform
import psutil
import shutil
import requests
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import GPUtil
import os
import tempfile
import time

# Training simple AI model
sample_data = {
    "CPU Usage (%)": [10, 15, 20, 50, 55, 80],
    "RAM Usage (%)": [30, 35, 40, 70, 75, 85],
    "Disk Usage (%)": [20, 40, 30, 60, 65, 90],
    "Status": ["Normal", "Normal", "Normal", "Medium Load", "Medium Load", "High Load"]
}

def train_ai_model():
    df = pd.DataFrame(sample_data)
    X = df[["CPU Usage (%)", "RAM Usage (%)", "Disk Usage (%)"]]
    y = df["Status"]
    model = RandomForestClassifier()
    model.fit(X, y)
    return model

ai_model = train_ai_model()

def get_system_info():
    info = {}
    info["Operating System"] = platform.system()
    info["OS Version"] = platform.version()
    info["CPU Cores"] = psutil.cpu_count(logical=True)
    info["CPU Usage (%)"] = psutil.cpu_percent(interval=1)
    info["RAM Usage (%)"] = psutil.virtual_memory().percent
    info["Disk Usage (%)"] = psutil.disk_usage('/').percent
    try:
        temps = psutil.sensors_temperatures()
        info["CPU Temperature (°C)"] = temps['coretemp'][0].current
    except:
        info["CPU Temperature (°C)"] = "N/A"
    try:
        gpus = GPUtil.getGPUs()
        info["GPU Temperature (°C)"] = gpus[0].temperature if gpus else "N/A"
    except:
        info["GPU Temperature (°C)"] = "N/A"
    return info

def ai_based_diagnosis(system_data, model):
    try:
        X = np.array([[system_data["CPU Usage (%)"], system_data["RAM Usage (%)"], system_data["Disk Usage (%)"]]])
        prediction = model.predict(X)
        return prediction[0]
    except:
        return "Unknown"

def send_to_server(data):
    try:
        response = requests.post("http://localhost:5000/api/report", json=data)
        print("✅ Sent to server:", response.json())
    except Exception as e:
        print("❌ Failed to send:", e)

def main():
    while True:
        print("⏳ Collecting system data...")
        sys_info = get_system_info()
        diagnosis = ai_based_diagnosis(sys_info, ai_model)
        sys_info["AI Diagnosis"] = diagnosis

        send_to_server(sys_info)
        time.sleep(10)  # send every 10 seconds

if __name__ == "__main__":
    main()
