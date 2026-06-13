# main.py

import time
import csv
import os
from datetime import datetime

from simulation.appliance_simulator import ApplianceSimulator
from simulation.energy_engine import EnergyEngine
from simulation.alert_engine import AlertEngine
from simulation.cost_calculator import CostCalculator

from visualization.charts import run_all
from visualization.dashboard_generator import generate_dashboard
from reports.pdf_report import generate_pdf


# ----------------------------
# CONFIGURATION
# ----------------------------
TIME_STEPS = 50          # simulation cycles
TIME_INTERVAL = 1        # seconds per step
CSV_FILE = "data/energy_data.csv"

os.makedirs("data", exist_ok=True)


# ----------------------------
# INITIALIZE SYSTEM MODULES
# ----------------------------
simulator = ApplianceSimulator()
energy_engine = EnergyEngine(voltage=230)
alert_engine = AlertEngine()
cost_calculator = CostCalculator(rate_per_kwh=8)


# ----------------------------
# CSV SETUP
# ----------------------------
with open(CSV_FILE, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "timestamp",
        "total_current",
        "power_w",
        "energy_kwh",
        "cost_inr",
        "alerts"
    ])


# ----------------------------
# MAIN SIMULATION LOOP
# ----------------------------
print("\n⚡ Smart Home Energy Monitoring System Starting...\n")

for step in range(TIME_STEPS):

    timestamp = datetime.now().isoformat()

    # 1. Appliance simulation
    current, appliance_states = simulator.step(step)

    # 2. Energy calculation
    energy_data = energy_engine.step(current, TIME_INTERVAL)

    # 3. Alerts
    alert_data = alert_engine.check_alerts(
        energy_data["power_w"],
        current,
        appliance_states
    )

    # 4. Cost calculation
    cost_data = cost_calculator.get_breakdown(
        energy_data["energy_kwh_total"]
    )

    # 5. Display output (terminal dashboard style)
    print(f"\nStep {step+1}")
    print(f"Current: {current:.2f} A")
    print(f"Power: {energy_data['power_w']} W")
    print(f"Energy: {energy_data['energy_kwh_total']} kWh")
    print(f"Cost: ₹{cost_data['total_cost_inr']}")
    print(f"Alerts: {alert_data['alerts']}")

    # 6. Save to CSV
    with open(CSV_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            timestamp,
            round(current, 3),
            energy_data["power_w"],
            energy_data["energy_kwh_total"],
            cost_data["total_cost_inr"],
            "|".join(alert_data["alerts"])
        ])

    time.sleep(TIME_INTERVAL)


# ----------------------------
# POST-PROCESSING (VISUALS + REPORTS)
# ----------------------------
print("\n📊 Generating Charts, Dashboard & PDF Report...\n")

run_all()
generate_dashboard()
generate_pdf()

print("\n✅ Simulation Complete!")
print("📁 Data saved to data/energy_data.csv")
print("📊 Outputs generated in /outputs folder")