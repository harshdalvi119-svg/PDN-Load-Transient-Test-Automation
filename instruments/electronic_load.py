"""
Keithley 2380 Electronic Load Driver
"""

from instruments.visa_manager import VisaManager
import config


class ElectronicLoad:

    def __init__(self):

        self.load = VisaManager(config.ELECTRONIC_LOAD)

    def connect(self):

        return self.load.connect()

    def is_connected(self):

        return self.load.connected

    def reset(self):

        if not self.is_connected():

            print("Simulated electronic load reset")

            return

        self.load.write("*RST")

    def constant_current(self, current):

        if not self.is_connected():

            print(f"Simulated electronic load constant current mode {current} A")

            return

        self.load.write("MODE CC")
        self.load.write(f"CURR {current}")

    def dynamic_mode(self,
                     low_current,
                     high_current,
                     frequency):

        if not self.is_connected():

            print("Simulated electronic load dynamic mode")

            return

        self.load.write("MODE DYNAMIC")

        self.load.write(f"CURR:LOW {low_current}")

        self.load.write(f"CURR:HIGH {high_current}")

        self.load.write(f"FREQ {frequency}")

    def load_on(self):

        if not self.is_connected():

            print("Simulated electronic load on")

            return

        self.load.write("INPUT ON")

    def load_off(self):

        if not self.is_connected():

            print("Simulated electronic load off")

            return

        self.load.write("INPUT OFF")

    def close(self):

        self.load.close()