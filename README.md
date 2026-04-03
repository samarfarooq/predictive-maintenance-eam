# Predictive Maintenance System | Enterprise Asset Management

A Python-based industrial IoT prototype designed to transition manufacturing assets from reactive to predictive maintenance. This project demonstrates the integration of mechatronic principles with data-driven decision-making.

## 🚀 Key Features
- **Sensor Simulation:** Generates synthetic motor telemetry (Temperature & Vibration) with Gaussian noise.
- **Signal Processing:** Implements a **3-second rolling average filter** to eliminate stochastic sensor jitter.
- **Anomaly Detection:** Automated flagging of sustained thermal and vibration excursions.
- **Maintenance Trigger:** Generates SAP-ready CSV logs for maintenance work orders.

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Libraries:** Pandas, NumPy, Matplotlib
- **Methodology:** Agile (Scrum), Systems Engineering

## 📁 Project Structure
- `/scripts`: Core Python logic (Simulator, Detector, Plotter).
- `/data`: Telemetry logs and generated maintenance tickets.
- `/docs`: Visual reports and project documentation.

## ⚙️ How to Run
1. **Initialize Environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt