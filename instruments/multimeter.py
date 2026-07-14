"""
Keithley DMM6500 Driver
"""

from instruments.visa_manager import VisaManager
import config


class DigitalMultimeter:

    def __init__(self):

        self.dmm = VisaManager(config.DMM)

    def connect(self):

        return self.dmm.connect()

    def is_connected(self):

        return self.dmm.connected

    def reset(self):

        if not self.is_connected():

            print("Simulated DMM reset")

            return

        self.dmm.write("*RST")

    def measure_voltage(self):

        if not self.is_connected():

            print("Simulated DMM voltage measurement")

            return 0.0

        value = self.dmm.query("MEAS:VOLT:DC?")

        try:

            return float(value)

        except Exception:

            return 0.0

    def measure_current(self):

        if not self.is_connected():

            print("Simulated DMM current measurement")

            return 0.0

        value = self.dmm.query("MEAS:CURR:DC?")

        try:

            return float(value)

        except Exception:

            return 0.0

    def close(self):

        self.dmm.close()