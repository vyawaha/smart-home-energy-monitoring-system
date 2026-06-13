# simulation/appliance_simulator.py

import math
import random
from datetime import datetime


class Appliance:
    """
    Represents a simulated electrical appliance with:
    - ON/OFF state
    - Base power consumption
    - Realistic fluctuation model
    """

    def __init__(self, name, base_current, duty_cycle, phase_shift=0):
        self.name = name
        self.base_current = base_current  # Amps
        self.duty_cycle = duty_cycle      # probability of being ON
        self.phase_shift = phase_shift
        self.is_on = False

    def update_state(self, timestep):
        """
        Deterministic pseudo-random ON/OFF behavior using sine wave + duty cycle
        """
        wave = math.sin(timestep + self.phase_shift)

        # Convert wave into ON probability window
        threshold = (wave + 1) / 2

        self.is_on = threshold < self.duty_cycle

    def get_current(self, timestep):
        """
        Returns current draw in Amps.
        Adds realistic fluctuation when ON.
        """
        if not self.is_on:
            return 0.0

        fluctuation = 1 + 0.1 * math.sin(timestep * 2 + self.phase_shift)
        noise = random.uniform(-0.05, 0.05)

        return max(0.1, self.base_current * fluctuation + noise)


class ApplianceSimulator:
    """
    Simulates multiple home appliances in a deterministic environment.
    """

    def __init__(self):
        self.appliances = [
            Appliance("Fan", 0.6, 0.8, 0.1),
            Appliance("Light", 0.4, 0.7, 0.5),
            Appliance("Refrigerator", 1.2, 0.95, 1.0),
            Appliance("TV", 1.0, 0.5, 1.5),
            Appliance("AC", 4.5, 0.3, 2.0),
            Appliance("WashingMachine", 3.0, 0.2, 2.5),
        ]

    def step(self, timestep):
        """
        Returns aggregated current of all appliances.
        """
        total_current = 0.0
        state_snapshot = {}

        for app in self.appliances:
            app.update_state(timestep)
            current = app.get_current(timestep)

            state_snapshot[app.name] = {
                "is_on": app.is_on,
                "current": round(current, 3)
            }

            total_current += current

        return total_current, state_snapshot