"""
oscilloscope.py
Keysight DSOX6004A Driver
Author: Harshad Dalvi

Functions:
- Connect Oscilloscope
- Configure Channel
- Configure Timebase
- Configure Trigger
- Measure Voltage
- Measure Ripple
- Save Screenshot
- Save Waveform Data
"""

import os
import time
from instruments.visa_manager import VisaManager
import config


class Oscilloscope:

    def __init__(self):

        self.scope = VisaManager(config.OSCILLOSCOPE)

    ##################################################

    def connect(self):

        return self.scope.connect()

    def is_connected(self):

        return self.scope.connected

    ##################################################

    def reset(self):

        if not self.is_connected():

            print("Simulated oscilloscope reset")

            return

        self.scope.write("*RST")

    ##################################################

    def autoscale(self):

        if not self.is_connected():

            print("Simulated oscilloscope autoscale")

            return

        self.scope.write(":AUToscale")

    ##################################################

    def select_channel(self, channel=1):

        self.scope.write(f":CHANnel{channel}:DISPlay ON")

    ##################################################

    def set_timebase(self, scale):

        if not self.is_connected():

            print(f"Simulated oscilloscope timebase set to {scale}")

            return

        self.scope.write(f":TIMebase:SCALe {scale}")

    ##################################################

    def set_vertical_scale(self, channel, scale):

        if not self.is_connected():

            print(f"Simulated oscilloscope vertical scale for channel {channel} set to {scale}")

            return

        self.scope.write(f":CHANnel{channel}:SCALe {scale}")

    ##################################################

    def set_trigger(self, channel=1, level=1.0):

        if not self.is_connected():

            print(f"Simulated oscilloscope trigger set on channel {channel} at level {level}")

            return

        self.scope.write(":TRIGger:MODE EDGE")
        self.scope.write(f":TRIGger:EDGE:SOURce CHANnel{channel}")
        self.scope.write(f":TRIGger:EDGE:LEVel {level}")

    ##################################################

    def single_capture(self):

        if not self.is_connected():

            print("Simulated oscilloscope single capture")

            return

        self.scope.write(":SINGLE")

    ##################################################

    def run(self):

        if not self.is_connected():

            print("Simulated oscilloscope run")

            return

        self.scope.write(":RUN")

    ##################################################

    def stop(self):

        if not self.is_connected():

            print("Simulated oscilloscope stop")

            return

        self.scope.write(":STOP")

    ##################################################

    def measure_voltage(self, channel=1):

        if not self.is_connected():

            print("Simulated oscilloscope voltage measurement")

            return 0.0

        cmd = f":MEASure:VMAX? CHANnel{channel}"

        value = self.scope.query(cmd)

        try:

            return float(value)

        except Exception:

            return 0.0

    ##################################################

    def measure_vmin(self, channel=1):

        if not self.is_connected():

            print("Simulated oscilloscope minimum voltage measurement")

            return 0.0

        cmd = f":MEASure:VMIN? CHANnel{channel}"

        value = self.scope.query(cmd)

        try:

            return float(value)

        except Exception:

            return 0.0

    ##################################################

    def measure_vpp(self, channel=1):

        if not self.is_connected():

            return 0.0

        cmd = f":MEASure:VPP? CHANnel{channel}"

        value = self.scope.query(cmd)

        try:

            return float(value)

        except Exception:

            return 0.0

    ##################################################

    def calculate_ripple(self, channel=1):

        if not self.is_connected():

            print("Simulated oscilloscope ripple calculation")

            return 0.01

        ripple = self.measure_vpp(channel)

        return ripple

    ##################################################

    def measure_overshoot(self, expected_voltage, channel=1):

        if not self.is_connected():

            return 0.0

        vpeak = self.measure_voltage(channel)

        return max(0.0, vpeak - expected_voltage)

    ##################################################

    def measure_undershoot(self, expected_voltage, channel=1):

        if not self.is_connected():

            return 0.0

        vmin = self.measure_vmin(channel)

        return max(0.0, expected_voltage - vmin)

    ##################################################

    def save_screenshot(self, filename):

        folder = config.WAVEFORM_FOLDER

        if not os.path.exists(folder):
            os.makedirs(folder)

        full_path = os.path.join(folder, filename)

        print("Saving Screenshot...")

        try:

            image = self.scope.instrument.query_binary_values(
                ":DISPlay:DATA? PNG",
                datatype='B',
                container=bytes
            )

            with open(full_path, "wb") as f:
                f.write(image)

            print("Saved :", full_path)

        except Exception as e:

            print(e)

    ##################################################

    def save_waveform_csv(self, filename):

        folder = config.WAVEFORM_FOLDER

        if not os.path.exists(folder):
            os.makedirs(folder)

        full_path = os.path.join(folder, filename)

        if not self.is_connected():

            print(f"Simulated waveform CSV saved to {full_path}")

            with open(full_path, "w") as file:

                file.write("simulated waveform data")

            return

        self.scope.write(":WAVeform:FORMat ASCII")

        data = self.scope.query(":WAVeform:DATA?")

        with open(full_path, "w") as file:

            file.write(data)

        print("Waveform Saved")

    ##################################################

    def close(self):

        self.scope.close()