import pandas as pd
import os

def run_analysis():
    file_path = 'data/sensor_logs.csv'
    if not os.path.exists(file_path):
        print("[ERROR] Run simulator first!")
        return

    df = pd.read_csv(file_path)
    
    print("--- Running Advanced Predictive Analytics (Moving Average) ---")
    
    # 1. Statistical Smoothing: Calculate the average of the last 3 readings
    # This prevents 'False Positives' from random sensor spikes
    df['Smooth_Temp'] = df['Temperature'].rolling(window=3).mean()
    df['Smooth_Vib'] = df['Vibration'].rolling(window=3).mean()
    
    # 2. Advanced Threshold Logic
    # We only trigger an alert if the SUSTAINED average is too high
    TEMP_LIMIT = 62.5 
    VIB_LIMIT = 0.050
    
    anomalies = df[(df['Smooth_Temp'] > TEMP_LIMIT) | (df['Smooth_Vib'] > VIB_LIMIT)]
    
    if not anomalies.empty:
        print(f"\n[ALERT] {len(anomalies)} Sustained Anomalies Detected!")
        # We show the 'Smooth' values to prove our calculation
        print(anomalies[['Timestamp', 'Smooth_Temp', 'Smooth_Vib']])
        anomalies.to_csv('data/maintenance_tickets.csv', index=False)
    else:
        print("\n[OK] System stable. No sustained anomalies detected.")

if __name__ == "__main__":
    run_analysis()