# simulation/energy_engine.py

from datetime import datetime


class EnergyEngine:
    """
    Converts current readings into:
    - Power (W)
    - Energy (Wh, kWh)
    - Running totals
    """

    def __init__(self, voltage=230):
        self.voltage = voltage
        self.total_energy_Wh = 0.0
        self.last_timestamp = None

    def compute_power(self, current):
        """
        Power = Voltage × Current
        """
        return self.voltage * current

    def update_energy(self, power_watts, timestep_seconds=1):
        """
        Energy accumulation in Wh
        """
        energy_Wh = power_watts * (timestep_seconds / 3600)
        self.total_energy_Wh += energy_Wh
        return energy_Wh

    def get_energy_kwh(self):
        """
        Convert Wh → kWh
        """
        return self.total_energy_Wh / 1000

    def step(self, current, timestep_seconds=1):
        """
        Full pipeline:
        current → power → energy
        """

        power = self.compute_power(current)
        energy_added = self.update_energy(power, timestep_seconds)

        return {
            "timestamp": datetime.now().isoformat(),
            "voltage": self.voltage,
            "current": round(current, 3),
            "power_w": round(power, 2),
            "energy_wh_step": round(energy_added, 6),
            "energy_kwh_total": round(self.get_energy_kwh(), 6)
        }