"""
statistics.py

Calculates statistics for the measurements.
"""

import pandas as pd


class Statistics:

    def __init__(self, csv_file):

        self.data = pd.read_csv(csv_file)

    ###################################################

    def voltage_statistics(self):

        return {

            "Minimum":

                self.data[
                    "Measured Voltage (V)"
                ].min(),

            "Maximum":

                self.data[
                    "Measured Voltage (V)"
                ].max(),

            "Average":

                self.data[
                    "Measured Voltage (V)"
                ].mean(),

            "Standard Deviation":

                self.data[
                    "Measured Voltage (V)"
                ].std()

        }

    ###################################################

    def ripple_statistics(self):

        return {

            "Minimum":

                self.data[
                    "Ripple (V)"
                ].min(),

            "Maximum":

                self.data[
                    "Ripple (V)"
                ].max(),

            "Average":

                self.data[
                    "Ripple (V)"
                ].mean(),

            "Standard Deviation":

                self.data[
                    "Ripple (V)"
                ].std()

        }

    ###################################################

    def total_pass(self):

        return len(

            self.data[
                self.data["Status"] == "PASS"
            ]

        )

    ###################################################

    def total_fail(self):

        return len(

            self.data[
                self.data["Status"] == "FAIL"
            ]

        )