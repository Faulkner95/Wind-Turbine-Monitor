# Wind Turbine Monitoring System
# INA219 Voltage and Current Sensor Driver

import struct


class INA219:

    CONFIG_REGISTER = 0x00
    SHUNT_REGISTER = 0x01
    BUS_REGISTER = 0x02

    def __init__(self, i2c, address=0x40, shunt_ohms=0.1):
        self.i2c = i2c
        self.address = address
        self.shunt_ohms = shunt_ohms

        self.configure()

    def write_register(self, register, value):
        data = struct.pack(">H", value)
        self.i2c.writeto_mem(self.address, register, data)

    def read_register(self, register, signed=False):
        data = self.i2c.readfrom_mem(
            self.address, register, 2
        )

        return struct.unpack(
            ">h" if signed else ">H", data
        )[0]

    def configure(self):
        self.write_register(self.CONFIG_REGISTER, 0x399F)

    def read_voltage(self):
        raw = self.read_register(self.BUS_REGISTER)
        return (raw >> 3) * 0.004

    def read_shunt_voltage(self):
        raw = self.read_register(
            self.SHUNT_REGISTER, signed=True
        )
        return raw * 0.00001

    def read_current(self):
        return self.read_shunt_voltage() / self.shunt_ohms

    def read_power(self):
        return self.read_voltage() * self.read_current()

    def read_all(self):
        voltage = self.read_voltage()
        current = self.read_current()

        return {
            "voltage": round(voltage, 3),
            "current": round(current, 3),
            "power": round(voltage * current, 3)
        }