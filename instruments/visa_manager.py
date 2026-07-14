"""
visa_manager.py
Common VISA communication class
"""

import pyvisa


class VisaManager:
    def __init__(self, resource_name):
        self.resource_name = resource_name
        self.rm = None
        self.instrument = None
        self.connected = False

    def connect(self):
        try:
            self.rm = pyvisa.ResourceManager()
            self.instrument = self.rm.open_resource(self.resource_name)

            self.instrument.timeout = 5000
            self.instrument.write_termination = '\n'
            self.instrument.read_termination = '\n'

            self.connected = True
            print(f"Connected : {self.resource_name}")

            try:
                print("Instrument :", self.instrument.query("*IDN?"))
            except Exception:
                pass

            return True

        except Exception as e:
            self.connected = False
            self.instrument = None
            print("Connection Error")
            print(e)
            return False

    def write(self, command):
        if not self.connected or self.instrument is None:
            print("Write Error : Instrument not connected")
            return

        try:
            self.instrument.write(command)
        except Exception as e:
            print("Write Error :", e)

    def query(self, command):
        if not self.connected or self.instrument is None:
            print("Query Error : Instrument not connected")
            return ""

        try:
            return self.instrument.query(command)
        except Exception as e:
            print("Query Error :", e)
            return ""

    def read(self):
        if not self.connected or self.instrument is None:
            print("Read Error : Instrument not connected")
            return ""

        try:
            return self.instrument.read()
        except Exception as e:
            print("Read Error :", e)
            return ""

    def close(self):
        try:
            if self.instrument:
                self.instrument.close()

            if self.rm:
                self.rm.close()

            print("Instrument Closed")

        except Exception as e:
            print(e)