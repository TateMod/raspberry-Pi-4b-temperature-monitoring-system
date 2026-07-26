# Import Python libraries
from gpiozero import LED, Buzzer
import time
# Set up the LEDs and Buzzer
class AlertSystem:
    def __init__(self):#setting pins and varabuls

        self.red_led = LED(18)
        self.blue_led = LED(24)
        self.buzzer = Buzzer(22)
        #self.clear_alert()
    def check_temperature(self, temp, threshold=35.0):#chage for threshold also change config file
        print(f"Checking temperature: {temp}°C against threshold: {threshold}°C")

        if temp <= threshold:#setting pysical out puts based on temp
            print("safe temprture")

            self.blue_led.on()
            self.red_led.off()
            self.buzzer.off()
    
        elif temp > threshold:#if threshold is exceded alerts 
            print(f"WARNING: Temperature {temp}C exceeds threshold {threshold}C")
            self.blue_led.off()
            self.red_led.on()
            self.buzzer.on()
    
            time.sleep(0.5)
            self.buzzer.off()




