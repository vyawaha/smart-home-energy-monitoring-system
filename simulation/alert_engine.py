# simulation/alert_engine.py

class AlertEngine:
    """
    Detects abnormal energy behavior in the system.
    """

    def __init__(self):
        self.alert_history = []

    def check_alerts(self, power_w, current_a, appliance_states):
        alerts = []

        # High power usage
        if power_w > 3000:
            alerts.append("HIGH_POWER_USAGE")

        # Overload condition
        if current_a > 15:
            alerts.append("OVERLOAD_RISK")

        # Waste detection (low power but system active)
        active_appliances = sum(1 for a in appliance_states.values() if a["is_on"])

        if active_appliances > 0 and power_w < 50:
            alerts.append("ANOMALY_LOW_POWER")

        # Save history
        if alerts:
            self.alert_history.append(alerts)

        return {
            "alerts": alerts,
            "alert_triggered": len(alerts) > 0
        }