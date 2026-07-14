"""
csv_logger.py

Creates and updates the measurement CSV file.

Author : Harshad Dalvi
"""

import csv
import os
from datetime import datetime
import config


class CSVLogger:

    def __init__(self):

        self.folder = config.CSV_FOLDER

        if not os.path.exists(self.folder):
            os.makedirs(self.folder)

        self.filename = os.path.join(
            self.folder,
            "measurements.csv"
        )

        self.create_file()

    ####################################################

    def create_file(self):

        expected_header = [
            "Timestamp",
            "Rail",
            "Expected Voltage (V)",
            "Measured Voltage (V)",
            "Current (A)",
            "Ripple (V)",
            "Overshoot (V)",
            "Undershoot (V)",
            "Status",
            "Waveform PNG",
            "Waveform CSV"
        ]

        if os.path.exists(self.filename):
            with open(self.filename, "r", newline="") as file:
                reader = csv.reader(file)
                rows = list(reader)

            if not rows or rows[0] != expected_header:
                archive_name = self.filename.replace(
                    ".csv",
                    f"_old_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
                )
                os.rename(self.filename, archive_name)
                print(f"Archived old CSV to {archive_name}")
            else:
                return

        with open(self.filename,
                  "w",
                  newline="") as file:

            writer = csv.writer(file)

            writer.writerow(expected_header)

    ####################################################

    def log(
            self,
            rail,
            expected_voltage,
            measured_voltage,
            current,
            ripple,
            overshoot,
            undershoot,
            status,
            waveform_png,
            waveform_csv
    ):

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        with open(
                self.filename,
                "a",
                newline=""
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                timestamp,
                rail,
                expected_voltage,
                measured_voltage,
                current,
                ripple,
                overshoot,
                undershoot,
                status,
                waveform_png,
                waveform_csv
            ])

    ####################################################

    def get_filename(self):

        return self.filename