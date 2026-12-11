# Wind Turbine Monitoring System
# Telemetry Processing

from config import ENERGY_PERIOD


class Telemetry:

    def __init__(self):
        self.reset()

    def reset(self):
        self.energy_wh = 0.0
        self.peak_power = 0.0
        self.peak_rpm = 0
        self.total_rpm = 0.0
        self.sample_count = 0
        self.elapsed_seconds = 0.0
        self.last_period_wh = 0.0

    def update(self, readings, elapsed_seconds):

        voltage = readings["voltage"]
        current = readings["current"]
        rpm = readings["rpm"]

        # Calculate instantaneous power
        power = voltage * current

        # Calculate generated energy
        generated_power = max(0, power)

        self.energy_wh += (
            generated_power * elapsed_seconds
        ) / 3600

        # Track peak measurements
        self.peak_power = max(self.peak_power, power)
        self.peak_rpm = max(self.peak_rpm, rpm)

        # Calculate average RPM
        self.total_rpm += rpm
        self.sample_count += 1

        average_rpm = self.total_rpm / self.sample_count

        # Track elapsed time
        self.elapsed_seconds += elapsed_seconds

        telemetry = {
            "voltage": round(voltage, 3),
            "current": round(current, 3),
            "power_w": round(power, 3),
            "rpm": round(rpm, 2),
            "energy_wh": round(self.energy_wh, 4),
            "energy_kwh": round(self.energy_wh / 1000, 6),
            "peak_power_w": round(self.peak_power, 3),
            "peak_rpm": self.peak_rpm,
            "average_rpm": round(average_rpm, 2),
            "elapsed_seconds": self.elapsed_seconds
        }

        # Reset statistics after 24 hours
        if self.elapsed_seconds >= ENERGY_PERIOD:
            completed_energy = self.energy_wh
            self.reset()
            self.last_period_wh = completed_energy
            telemetry["period_complete"] = True
        else:
            telemetry["period_complete"] = False

        telemetry["last_period_wh"] = self.last_period_wh

        return telemetry