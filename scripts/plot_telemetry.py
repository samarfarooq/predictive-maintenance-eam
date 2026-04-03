import pandas as pd
import matplotlib.pyplot as plt
import os

def generate_report():
    file_path = 'data/sensor_logs.csv'
    if not os.path.exists(file_path):
        print("[ERROR] No data to plot!")
        return

    df = pd.read_csv(file_path)

    # Create a professional 2-panel plot
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

    # --- Plot 1: Temperature ---
    ax1.plot(df['Timestamp'], df['Temperature'], color='blue', label='Actual Temp')
    ax1.axhline(y=64, color='red', linestyle='--', label='Critical Threshold (64C)')
    ax1.set_ylabel('Temperature (°C)')
    ax1.set_title('Industrial Motor: Predictive Maintenance Analytics')
    ax1.legend()

    # --- Plot 2: Vibration ---
    ax2.plot(df['Timestamp'], df['Vibration'], color='green', label='Actual Vibration')
    ax2.axhline(y=0.055, color='orange', linestyle='--', label='Warning Threshold (0.055g)')
    ax2.set_ylabel('Vibration (g)')
    ax2.set_xlabel('Timestamp')
    ax2.legend()

    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Save the professional report image
    plt.savefig('docs/maintenance_report.png')
    print("\n[SUCCESS] Visual report saved to docs/maintenance_report.png")
    plt.show()

if __name__ == "__main__":
    generate_report()