# Wind Turbine Monitoring System
# Sensor Integration

import config


class Sensors:

    def __init__(self):

        self.simulation = config.SIMULATION_MODE

        if self.simulation:
            import random
            self.random = random

        else:
            from machine import Pin, I2C
            from lib.ina219 import INA219
            from lib.rpm import RPMSensor

            self.i2c = I2C(
                0,
                sda=Pin(config.I2C_SDA),
                scl=Pin(config.I2C_SCL),
                freq=config.I2C_FREQ
            )

            self.ina219 = INA219(
                self.i2c,
                address=config.INA219_ADDRESS
            )

            self.rpm_sensor = RPMSensor(
                config.RPM_PIN,
                config.MAGNETS_PER_REVOLUTION
            )

    def read_voltage(self):

        if self.simulation:
            return round(self.random.uniform(12.0, 15.0), 3)

        return self.ina219.read_voltage()

    def read_current(self):

        if self.simulation:
            return round(self.random.uniform(0.0, 2.5), 3)

        return self.ina219.read_current()

    def read_rpm(self):

        if self.simulation:
            return self.random.randint(0, 350)

        return self.rpm_sensor.read_rpm()

    def read_all(self):

        return {
            "voltage": self.read_voltage(),
            "current": self.read_current(),
            "rpm": self.read_rpm()
        }