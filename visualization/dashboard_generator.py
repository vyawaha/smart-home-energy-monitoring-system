# visualization/dashboard_generator.py

import matplotlib.pyplot as plt
import os
import pandas as pd

DATA_FILE = "data/energy_data.csv"
OUTPUT_FILE = "outputs/dashboards/dashboard.png"

os.makedirs("outputs/dashboards", exist_ok=True)


def generate_dashboard():
    df = pd.read_csv(DATA_FILE)

    plt.figure(figsize=(10, 6))

    plt.subplot(3, 1, 1)
    plt.plot(df["power_w"], label="Power (W)")
    plt.legend()

    plt.subplot(3, 1, 2)
    plt.plot(df["energy_kwh"], label="Energy (kWh)", color="green")
    plt.legend()

    plt.subplot(3, 1, 3)
    plt.plot(df["cost_inr"], label="Cost (₹)", color="red")
    plt.legend()

    plt.tight_layout()
    plt.savefig(OUTPUT_FILE)
    plt.close()

    print(f"📊 Dashboard saved at {OUTPUT_FILE}")