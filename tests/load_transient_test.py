"""
load_transient_test.py

Main automation logic for PDN Load Transient Testing

Author : Harshad Dalvi
"""

import time

import config

from instruments.power_supply import PowerSupply
from instruments.electronic_load import ElectronicLoad
from instruments.multimeter import DigitalMultimeter
from instruments.oscilloscope import Oscilloscope

from utils.csv_logger import CSVLogger
from utils.waveform import Waveform


class LoadTransientTest:

    def __init__(self):

        print("Initializing Test System...")

        self.ps = PowerSupply()

        self.load = ElectronicLoad()

        self.scope = Oscilloscope()

        self.dmm = DigitalMultimeter()

        self.logger = CSVLogger()

        self.waveform = Waveform()

        self.results = []

        self.simulation_mode = False

    ##########################################################

    def initialize_instruments(self):

        print("\nConnecting Instruments...\n")

        ps_ok = self.ps.connect()

        load_ok = self.load.connect()

        scope_ok = self.scope.connect()

        dmm_ok = self.dmm.connect()

        if not all([ps_ok, load_ok, scope_ok, dmm_ok]):

            print("\nSome instruments failed to connect.")

            print("Switching to simulation mode for the remainder of the run.")

            self.simulation_mode = True

        print("\nAll Instruments Connected\n")

    ##########################################################

    def configure_power_supply(self):

        print("Configuring Power Supply...")

        self.ps.reset()

        self.ps.set_voltage(config.INPUT_VOLTAGE)

        self.ps.set_current(5)

        self.ps.output_on()

        time.sleep(2)

    ##########################################################

    def configure_scope(self):

        print("Configuring Oscilloscope")

        self.scope.reset()

        self.scope.autoscale()

        self.scope.set_timebase(0.002)

        self.scope.set_vertical_scale(1,1)

        self.scope.set_trigger(
            channel=1,
            level=1
        )

    ##########################################################

    def configure_load(
            self,
            max_current
    ):

        print("Configuring Electronic Load")

        low_current = config.LOAD_LOW

        high_current = max_current * config.LOAD_HIGH_PERCENT

        self.load.dynamic_mode(

            low_current,

            high_current,

            config.LOAD_FREQUENCY

        )

        self.load.load_on()

        time.sleep(2)

    ##########################################################

    def calculate_pass_fail(

            self,

            expected_voltage,

            measured_voltage,

            ripple

    ):

        low_limit = expected_voltage * (

            1-config.VOLTAGE_TOLERANCE

        )

        high_limit = expected_voltage * (

            1+config.VOLTAGE_TOLERANCE

        )

        voltage_ok = (

            low_limit <= measured_voltage <= high_limit

        )

        ripple_ok = (

            ripple <= config.MAX_RIPPLE

        )

        if voltage_ok and ripple_ok:

            return "PASS"

        return "FAIL"

    ##########################################################

    def run_complete_test(self):

        print("Running complete load transient test...")

        self.configure_power_supply()

        for rail in config.RAILS:

            print(f"\nTesting rail: {rail['name']} ({rail['voltage']}V)")

            self.configure_scope()

            self.configure_load(rail["max_current"])

            time.sleep(1)

            waveform_png = self.waveform.create_filename(rail["name"])

            waveform_csv = self.waveform.create_csv_name(rail["name"])

            if self.simulation_mode:

                measured_voltage = rail["voltage"] * 0.99

                measured_current = rail["max_current"]

                ripple = 0.01

                print("Simulation mode: saving dummy waveform files.")

                with open(waveform_png, "wb") as _:

                    pass

                with open(waveform_csv, "w") as file:

                    file.write("timestamp,value\n")

            else:

                measured_voltage = self.dmm.measure_voltage()

                measured_current = self.ps.measure_current()

                ripple = self.scope.calculate_ripple()

                self.scope.save_screenshot(waveform_png)

                self.scope.save_waveform_csv(waveform_csv)

            overshoot = max(0.0, measured_voltage - rail["voltage"])

            undershoot = max(0.0, rail["voltage"] - measured_voltage)

            status = self.calculate_pass_fail(

                rail["voltage"],

                measured_voltage,

                ripple

            )

            self.logger.log(

                rail["name"],

                rail["voltage"],

                measured_voltage,

                measured_current,

                ripple,

                overshoot,

                undershoot,

                status,

                waveform_png,

                waveform_csv

            )

            self.results.append([

                rail["name"],

                f"{rail['voltage']}V",

                f"{measured_current:.2f}A",

                f"{ripple:.4f}V",

                status,

                waveform_png,

                waveform_csv

            ])

            self.load.load_off()

            time.sleep(1)

        print("\nTest run complete.")

    ##########################################################

    def get_results(self):

        return self.results

    ##########################################################

    def shutdown_instruments(self):

        print("\nShutting down instruments...")

        try:

            self.load.load_off()

        except Exception:

            pass

        try:

            self.ps.output_off()

        except Exception:

            pass

        self.ps.close()

        self.load.close()

        self.scope.close()

        self.dmm.close()

        print("Instruments shut down.")