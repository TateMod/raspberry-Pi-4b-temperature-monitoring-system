# SensorSimulator.py

import random
import time

class SensorSimulator:#range for temp readings
    def __init__(self, min_temp=20.0, max_temp=40.0):
        self.min_temp = min_temp
        self.max_temp = max_temp
    
    def read_temperature(self):
        return round(random.uniform(self.min_temp, self.max_temp), 2)
    
    def generate_continuous_readings(self, duration=10, interval=1):#setting duration and outputs
        readings = []
        for _ in range(duration):
            temp = self.read_temperature()
            readings.append(temp)
            print(f"simulated temperature: {temp} C")
            time.sleep(interval)
        return readings
       

