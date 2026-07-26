#datalogger


import csv
import os
from datetime import datetime

class Datalogger:
    def __init__(self, filename="temperature_log.csv", clear_on_start=False):
        self.filename = filename
        
        # Clear existing file if requested
        if clear_on_start and os.path.exists(filename):
            os.remove(filename)
            print(f"Previous log file cleared: {filename}")
        
        # Create new file with headers if it doesn't exist
        if not os.path.exists(filename):
            with open(self.filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Timestamp", "Temperature"])
                print("New log file created with headers")
    
    def log_temperature(self, temperature):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([timestamp, temperature])
            print(f"Logged: {timestamp} -> {temperature}°C")


