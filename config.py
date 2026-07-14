"""
config.py
Project Configuration File
"""

# VISA Resource Addresses
POWER_SUPPLY = "USB0::0x05E6::0x2230::1234567::INSTR"
ELECTRONIC_LOAD = "USB0::0x05E6::0x2380::7654321::INSTR"
OSCILLOSCOPE = "USB0::0x2A8D::0x1766::MY123456::INSTR"
DMM = "USB0::0x05E6::0x6500::987654::INSTR"

# Input Voltage
INPUT_VOLTAGE = 5.0

# Output Rails
RAILS = [
    {
        "name": "3V6",
        "voltage": 3.6,
        "max_current": 2.5
    },
    {
        "name": "1V8",
        "voltage": 1.8,
        "max_current": 3.0
    },
    {
        "name": "3V3",
        "voltage": 3.3,
        "max_current": 3.0
    },
    {
        "name": "2V5",
        "voltage": 2.5,
        "max_current": 1.5
    }
]

# Acceptance Criteria
VOLTAGE_TOLERANCE = 0.05
MAX_RIPPLE = 0.05      # 50mV

# Load Step
LOAD_LOW = 0.2
LOAD_HIGH_PERCENT = 1.0

# Test Parameters
LOAD_FREQUENCY = 1000
LOAD_PULSE_WIDTH = 0.005

# Output Folder
CSV_FOLDER = "csv"
REPORT_FOLDER = "reports"
WAVEFORM_FOLDER = "waveforms"