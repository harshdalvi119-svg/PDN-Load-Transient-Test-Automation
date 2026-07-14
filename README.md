# 🚀 PDN Load Transient Test Automation

Python-based automation project for qualifying a Satellite Power Distribution Network (PDN).

This project automates load transient testing using **Python**, **SCPI/PyVISA**, and laboratory instruments. It performs voltage measurements, captures waveforms, logs data, calculates statistics, and generates a PDF report.

---

# Project Overview

This project was developed as part of a **Junior Hardware Test Engineer Assessment**.

The script automates the complete PDN testing process by:

- Connecting to laboratory instruments
- Configuring Power Supply, Electronic Load, Oscilloscope and DMM
- Running Load Transient Test
- Capturing Waveforms
- Logging measurements into CSV
- Checking PASS / FAIL
- Calculating Statistics
- Generating a PDF Test Report

---

# Hardware Used

| Instrument | Model |
|------------|--------------------|
| Power Supply | Keithley 2230-30-1 |
| Electronic Load | Keithley 2380 Series |
| Oscilloscope | Keysight DSOX6004A |
| Digital Multimeter | Keithley DMM6500 |

---

# Software Used

- Python 3
- Visual Studio Code
- PyVISA
- Pandas
- NumPy
- ReportLab
- Matplotlib

---

# Project Structure

```
PDN_Load_Transient_Test
│
├── csv
├── instruments
├── reports
├── tests
├── utils
├── waveforms
│
├── config.py
├── main.py
├── requirements.txt
└── README.md
```

---

# Test Flow

```
Start
   │
   ▼
Connect Instruments
   │
   ▼
Configure Power Supply
   │
   ▼
Apply Load
   │
   ▼
Measure Voltage
   │
   ▼
Capture Waveform
   │
   ▼
Log CSV
   │
   ▼
Calculate Statistics
   │
   ▼
Generate PDF Report
   │
   ▼
PASS / FAIL
```

---

# Features

✅ Automated Instrument Initialization

✅ Load Transient Testing

✅ Voltage Measurement

✅ Waveform Capture

✅ CSV Logging

✅ PASS / FAIL Validation

✅ Statistics Calculation

✅ PDF Report Generation

---

# Sample Output

## Terminal Output

> Replace the image below with your screenshot.

![Terminal Output](images/terminal_output.png)

---

## Generated CSV

Example:

| Rail | Voltage | Current | Status |
|------|----------|----------|--------|
| 3V6 | 3.564V | 2.5A | PASS |
| 1V8 | 1.782V | 3A | PASS |
| 3V3 | 3.267V | 3A | PASS |
| 2V5 | 2.475V | 1.5A | PASS |

---

## Waveform Output

> Replace with one of your waveform screenshots.

![Waveform](images/waveform.png)

---

## PDF Test Report

The automation script generates a professional PDF report containing:

- Test Date
- Instrument Information
- Measured Values
- Statistics
- PASS / FAIL Summary

Example:

```
reports/
└── PDN_Test_Report.pdf
```

---

# Results

- CSV Measurement File
- Oscilloscope Waveform Images
- Waveform CSV Files
- PDF Report
- PASS / FAIL Summary

---

# How to Run

Install dependencies

```
pip install -r requirements.txt
```

Run

```
python main.py
```

---

# Future Improvements

- Real Instrument Communication using SCPI
- Live Oscilloscope Screenshot
- GUI using Tkinter
- Database Logging
- Email Report Generation

---

# Author

**Harshad Dalvi**

B.Tech Electronics Engineering

MIT Academy of Engineering, Pune
