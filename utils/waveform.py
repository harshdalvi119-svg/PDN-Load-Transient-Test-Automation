"""
waveform.py

Waveform helper functions.
"""

import os
from datetime import datetime
import config


class Waveform:

    def __init__(self):

        self.folder = config.WAVEFORM_FOLDER

        if not os.path.exists(self.folder):

            os.makedirs(self.folder)

    ###################################################

    def create_filename(self, rail):

        timestamp = datetime.now().strftime(

            "%Y%m%d_%H%M%S"

        )

        filename = f"{rail}_{timestamp}.png"

        return os.path.join(
            self.folder,
            filename
        )

    ###################################################

    def create_csv_name(self, rail):

        timestamp = datetime.now().strftime(

            "%Y%m%d_%H%M%S"

        )

        filename = f"{rail}_{timestamp}.csv"

        return os.path.join(
            self.folder,
            filename
        )