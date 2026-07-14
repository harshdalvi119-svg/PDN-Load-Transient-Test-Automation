"""Project configuration values."""

CSV_FOLDER = "csv"
REPORT_FOLDER = "reports"
WAVEFORM_FOLDER = "waveforms"

INPUT_VOLTAGE = 5.0
LOAD_LOW = 0.1
LOAD_HIGH_PERCENT = 0.5
LOAD_FREQUENCY = 1.0
VOLTAGE_TOLERANCE = 0.05
MAX_RIPPLE = 0.05

POWER_SUPPLY = "GPIB::1::INSTR"
ELECTRONIC_LOAD = "GPIB::2::INSTR"
DMM = "GPIB::3::INSTR"
OSCILLOSCOPE = "GPIB::4::INSTR"

RAILS = [
    {"name": "1V8", "voltage": 1.8, "max_current": 2.0},
    {"name": "2V5", "voltage": 2.5, "max_current": 2.0},
    {"name": "3V3", "voltage": 3.3, "max_current": 2.0},
    {"name": "3V6", "voltage": 3.6, "max_current": 2.0},
]
