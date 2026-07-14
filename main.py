"""
main.py

Power Distribution Network (PDN)
Automated Load Transient Test

Author : Harshad Dalvi
"""

import os

from tests.load_transient_test import LoadTransientTest

from utils.statistics import Statistics
from utils.report_generator import ReportGenerator
from utils.csv_logger import CSVLogger


def print_banner():

    print("=" * 60)
    print("      POWER DISTRIBUTION NETWORK AUTOMATION")
    print("      Automated Load Transient Testing")
    print("=" * 60)


def main():

    print_banner()

    logger = CSVLogger()

    test = LoadTransientTest()

    try:

        ####################################################
        # Connect Instruments
        ####################################################

        test.initialize_instruments()

        ####################################################
        # Run Complete Test
        ####################################################

        test.run_complete_test()

        ####################################################
        # Read CSV
        ####################################################

        csv_file = logger.get_filename()

        if not os.path.exists(csv_file):

            raise FileNotFoundError(
                "Measurement CSV file not found."
            )

        ####################################################
        # Calculate Statistics
        ####################################################

        stats = Statistics(csv_file)

        voltage_stats = stats.voltage_statistics()

        ####################################################
        # Generate PDF Report
        ####################################################

        report = ReportGenerator()

        report.generate(

            voltage_stats,

            test.get_results()

        )

        ####################################################
        # Display Summary
        ####################################################

        print("\n")

        print("=" * 60)
        print("TEST SUMMARY")
        print("=" * 60)

        print("Total PASS :", stats.total_pass())

        print("Total FAIL :", stats.total_fail())

        print("\nVoltage Statistics")

        for key, value in voltage_stats.items():

            print(f"{key:20}: {round(value,4)}")

        print("\nCSV File :")

        print(csv_file)

        print("\nPDF Report :")

        print(report.filename)

        print("\nAutomation Completed Successfully.")

    ########################################################

    except Exception as e:

        print("\nERROR OCCURRED")

        print(e)

    ########################################################

    finally:

        test.shutdown_instruments()

        print("\nProgram Finished.")


############################################################

if __name__ == "__main__":

    main()
