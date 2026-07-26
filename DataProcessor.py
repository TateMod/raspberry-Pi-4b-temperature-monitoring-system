#DataProcessor
import pandas as pd

class DataProcessor:#creating cvs file for temp info
    def __init__(self, filename="temperature_log.csv"):
        self.filename = filename
        self.temperature_readings = []
    def add_reading(self,temperature):
        self.temperature_readings.append(temperature)
    
    def compute_statistics(self):#calculates average ,min and max temps
        try:
            if not self.temperature_readings:
                return None, None, None
            mean_temp = sum(self.temperature_readings) / len(self.temperature_readings)
            max_temp = max(self.temperature_readings)
            min_temp = min(self.temperature_readings)
            return mean_temp, min_temp, max_temp        
             
                        #error handling                                 
        except Exception as e:
            print(f"Error processing data: {e}")
            return None, None, None
        
  

   