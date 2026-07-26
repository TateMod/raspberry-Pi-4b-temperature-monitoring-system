import time
from w1thermsensor import W1ThermSensor, Unit

class RealTemperatureSensor:#initilises with real temps sensor
    def __init__(self):
        try:
            self.sensor = W1ThermSensor()
            print("Temperature sensor initialized successfully")
        except Exception as e:
            print(f"Error initializing temperature sensor: {e}")
            raise
    
    def read_temperature(self):
        try:
            # Getting the tempreture in Celcius
            temp = self.sensor.get_temperature(Unit.DEGREES_C)
            return round(temp, 2)  # Rounds to 2 decimal places
        except Exception as e:
            print(f"Error reading temperature: {e}")
            return None