# ⚡ Smart Home Energy Monitoring System (Offline Advanced Simulation)

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Status](https://img.shields.io/badge/Status-Completed-success)
![IoT](https://img.shields.io/badge/Domain-IoT-orange)
![Simulation](https://img.shields.io/badge/Type-Offline%20Simulation-purple)
![License](https://img.shields.io/badge/License-MIT-green)
![Energy Monitoring](https://img.shields.io/badge/Energy-Monitoring-red)

⚡ A fully offline Smart Home Energy Monitoring System simulating real-world IoT energy analytics with visualization and reporting.



## 🚀 Overview
An advanced IoT-inspired Smart Home Energy Monitoring System built using Python that simulates real-time appliance-level electricity consumption, calculates energy usage and cost, detects anomalies, and automatically generates charts, dashboards, and PDF reports — all offline with no APIs or external services.

🔗 GitHub Repository: https://github.com/vyawaha/smart-home-energy-monitoring-system.git

---

## 🎯 Problem Statement
Electricity wastage in homes and small facilities goes unnoticed due to lack of real-time monitoring. This project solves that by simulating a smart energy monitoring system that provides visibility into consumption patterns, cost estimation, and anomaly detection.

---

## 🧠 Key Features
- 🔌 Realistic appliance-level energy simulation
- ⚡ Power, energy (kWh), and cost calculation
- 🚨 Overload and anomaly detection system
- 📊 Auto-generated charts (Matplotlib)
- 🖥️ Dashboard image generation
- 📄 PDF energy consumption report
- 💾 CSV-based time-series logging
- 🧠 Fully offline execution (no API required)

---

## 🏗️ Architecture
Appliance Simulator → Energy Engine → Alert Engine → Cost Calculator → Logger → Visualization → Reports

---

## 🧰 Tech Stack
- Python 3
- Pandas
- Matplotlib
- ReportLab
- CSV Data Pipeline

---

## 📁 Project Structure
Smart-Home-Energy-Monitoring-System/
│── main.py
│── simulation/
│── visualization/
│── reports/
│── data/
│── outputs/
│── requirements.txt

---

🔗 **Live GitHub Repository**  
👉 [Smart Home Energy Monitoring System](https://github.com/vyawaha/smart-home-energy-monitoring-system.git)

---

## ⚙️ How to Run

```bash
pip install -r requirements.txt
python main.py

📊 Outputs Generated
Power consumption trends
Energy usage graphs
Cost analysis charts
System dashboard image
PDF report (energy audit style)
CSV dataset

📸 Sample Outputs
## 📸 Outputs & Results

### ⚡ Power Trend
![Power Trend](./images/05_power_trend.png)

### 🔋 Energy Trend
![Energy Trend](./images/06_energy_trend.png)

### 💰 Cost Analysis
![Cost Trend](./images/07_cost_trend.png)

### 🖥️ Dashboard
![Dashboard](./images/08_dashboard.png)

### 📄 Report
![Report](./images/09_pdf_energy_report.png)

📈 Future Improvements
Real IoT hardware integration (ESP32)
MQTT-based live data streaming
Web dashboard (React/Flask)
Cloud deployment
Machine learning-based prediction


👨‍💻 Author
Muktai Vyawahare
Student Project | IoT + Data Simulation + Energy Analytics

⭐ If you like this project

Give it a star ⭐ and feel free to fork it.