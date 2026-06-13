# simulation/cost_calculator.py

class CostCalculator:
    """
    Calculates electricity bill from energy usage.
    """

    def __init__(self, rate_per_kwh=8):
        self.rate = rate_per_kwh

    def calculate_cost(self, energy_kwh):
        return energy_kwh * self.rate

    def get_breakdown(self, energy_kwh):
        cost = self.calculate_cost(energy_kwh)

        return {
            "energy_kwh": round(energy_kwh, 4),
            "rate_per_kwh": self.rate,
            "total_cost_inr": round(cost, 2)
        }