"""
Keithley 2230-30-1 Power Supply Driver
"""

from instruments.visa_manager import VisaManager
import config


class PowerSupply:

    def __init__(self):

        self.ps = VisaManager(config.POWER_SUPPLY)

    def connect(self):

        return self.ps.connect()

    def is_connected(self):

        return self.ps.connected

    def reset(self):

        if not self.is_connected():

            print("Simulated PowerSupply reset")

            return

        self.ps.write("*RST")

    def set_voltage(self, voltage):

        if not self.is_connected():

            print(f"Simulated power supply voltage set to {voltage} V")

            return

        self.ps.write(f"VOLT {voltage}")

    def set_current(self, current):

        if not self.is_connected():

            print(f"Simulated power supply current set to {current} A")

            return

        self.ps.write(f"CURR {current}")

    def output_on(self):

        if not self.is_connected():

            print("Simulated power output on")

            return

        self.ps.write("OUTP ON")

    def output_off(self):

        if not self.is_connected():

            print("Simulated power output off")

            return

        self.ps.write("OUTP OFF")

    def measure_voltage(self):

        value = self.ps.query("MEAS:VOLT?")

        try:

            return float(value)

        except Exception:

            return 0.0

    def measure_current(self):

        if not self.is_connected():

            print("Simulated power current measurement")

            return 0.0

        value = self.ps.query("MEAS:CURR?")

        try:

            return float(value)

        except Exception:

            return 0.0

    def close(self):

        self.ps.close()