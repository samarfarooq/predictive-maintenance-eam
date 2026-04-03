import pandas as pd
import numpy as np
import time
from datetime import datetime
import os

def generate_telemetry():
    # Ensure the data directory exists
    os.makedirs('data', exist_ok=True)
    
    print("--- Starting Industrial Sensor Simulation ---")
    
    results = []
    # We will simulate 20 readings (20 seconds)
    for i in range(20): 
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        # Simulating a motor: Normal temp is 60C, normal vibration is 0.04g
        temp = round(np.random.normal(60, 2), 2) 
        vibration = round(np.random.normal(0.04, 0.01), 3)
        
        # Logic: If temp > 64, mark as 'Warning'
        status = "Healthy" if temp < 64 else "Warning"
        
        results.append([timestamp, temp, vibration, status])
        print(f"[{timestamp}] Temp: {temp}C | Vib: {vibration}g | Status: {status}")
        time.sleep(1) 

    # Save to CSV using Pandas
    df = pd.DataFrame(results, columns=['Timestamp', 'Temperature', 'Vibration', 'Status'])
    df.to_csv('data/sensor_logs.csv', index=False)
    print("\n[SUCCESS] Simulation Complete. File saved: data/sensor_logs.csv")

if __name__ == "__main__":
    generate_telemetry()