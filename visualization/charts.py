# visualization/charts.py

import pandas as pd
import matplotlib.pyplot as plt
import os

DATA_FILE = "data/energy_data.csv"
OUTPUT_DIR = "outputs/charts"

os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_data():
    return pd.read_csv(DATA_FILE)


def generate_power_trend(df):
    plt.figure()
    plt.plot(df["power_w"], label="Power (W)")
    plt.title("Power Consumption Trend")
    plt.xlabel("Time Step")
    plt.ylabel("Power (W)")
    plt.legend()
    plt.savefig(f"{OUTPUT_DIR}/power_trend.png")
    plt.close()


def generate_energy_trend(df):
    plt.figure()
    plt.plot(df["energy_kwh"], label="Energy (kWh)", color="green")
    plt.title("Energy Consumption Trend")
    plt.xlabel("Time Step")
    plt.ylabel("Energy (kWh)")
    plt.legend()
    plt.savefig(f"{OUTPUT_DIR}/energy_trend.png")
    plt.close()


def generate_cost_trend(df):
    plt.figure()
    plt.plot(df["cost_inr"], label="Cost (₹)", color="red")
    plt.title("Electricity Cost Trend")
    plt.xlabel("Time Step")
    plt.ylabel("Cost (₹)")
    plt.legend()
    plt.savefig(f"{OUTPUT_DIR}/cost_trend.png")
    plt.close()


def run_all():
    df = load_data()
    generate_power_trend(df)
    generate_energy_trend(df)
    generate_cost_trend(df)

    print("✅ Charts generated successfully in outputs/charts/")