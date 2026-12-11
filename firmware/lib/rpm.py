# Wind Turbine Monitoring System
# A3144 Hall-Effect RPM Sensor Driver

import machine
import time


class RPMSensor:

    def __init__(self, pin, magnets=1):

        if magnets < 1:
            raise ValueError("At least one magnet is required")

        self.magnets = magnets
        self.pulse_count = 0
        self.last_time = time.ticks_ms()
        self.last_rpm = 0.0

        self.sensor = machine.Pin(
            pin,
            machine.Pin.IN,
            machine.Pin.PULL_UP
        )

        self.sensor.irq(
            trigger=machine.Pin.IRQ_FALLING,
            handler=self.count_pulse,
            hard=True
        )

    def count_pulse(self, pin):
        self.pulse_count += 1

    def read_rpm(self):

        irq_state = machine.disable_irq()

        current_time = time.ticks_ms()
        elapsed = time.ticks_diff(
            current_time, self.last_time
        )

        if elapsed <= 0:
            machine.enable_irq(irq_state)
            return self.last_rpm

        pulses = self.pulse_count
        self.pulse_count = 0
        self.last_time = current_time

        machine.enable_irq(irq_state)

        self.last_rpm = round(
            (pulses * 60000) /
            (elapsed * self.magnets),
            2
        )

        return self.last_rpm