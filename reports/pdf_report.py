# reports/pdf_report.py

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import pandas as pd
import os

DATA_FILE = "data/energy_data.csv"
OUTPUT_FILE = "outputs/reports/energy_report.pdf"

os.makedirs("outputs/reports", exist_ok=True)


def generate_pdf():
    df = pd.read_csv(DATA_FILE)

    c = canvas.Canvas(OUTPUT_FILE, pagesize=letter)
    c.setFont("Helvetica", 12)

    c.drawString(50, 750, "Smart Home Energy Monitoring Report")
    c.drawString(50, 720, f"Total Records: {len(df)}")

    c.drawString(50, 690, f"Total Energy (kWh): {df['energy_kwh'].iloc[-1]:.2f}")
    c.drawString(50, 660, f"Total Cost (₹): {df['cost_inr'].iloc[-1]:.2f}")

    c.drawString(50, 630, "System Status: ACTIVE SIMULATION")

    c.save()

    print(f"📄 PDF report generated at {OUTPUT_FILE}")