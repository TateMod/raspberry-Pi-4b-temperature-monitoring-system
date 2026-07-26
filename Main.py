#Main

import time

from SensorSimulator import SensorSimulator
from DataProcessor import DataProcessor
from Dashboard import Dashboard
from Datalogger import Datalogger
from Config import Config
from RealSensor import RealTemperatureSensor
from AlertSystem import AlertSystem

def main():
  #initialising files
  #sensor = SensorSimulator()#when you want to test using simulated data
  sensor = RealTemperatureSensor()# whe you want to use real data
  config = Config()
  threshold = config.get_threshold()
  dashboard = Dashboard()
  datalogger = Datalogger()
  data_processor = DataProcessor()
  alert_system = AlertSystem()
  temperature_readings = []
  
  datalogger = Datalogger(filename="temperature_log.csv")
  #to show system is starting
  print("starting temperature monitoring Simulation...")
  
  
  try:#main monitoring loop and running 30 times
    for _ in range (30):
        #getting temp reading from sensor
      temp = sensor.read_temperature()
      # temp data
      datalogger.log_temperature(temp)
      #temp for outputs
      temperature_readings.append(temp)
      data_processor.add_reading(temp)
      #clears the log when started
      datalogger = Datalogger(clear_on_start=True)
     #trigger alrt if temp exceeds threshold
      alert_system.check_temperature(temp, threshold)


#update dashboard realtime
      dashboard.update_graph(temperature_readings, threshold)
      time.sleep(1)#waits 1 second before each reading
#calulate and display stats of temp readings
      avg_temp, min_temp, max_temp = data_processor.compute_statistics()
      print(f"\nStatistics:\nAverage:{avg_temp: .2f} C/nMin:{min_temp: .2f} C/nMax:{max_temp: .2f}C")
      

  
  
  
  except KeyboardInterrupt:
    print("\nSimulation stopped")

if __name__ == "__main__":
  main()

         