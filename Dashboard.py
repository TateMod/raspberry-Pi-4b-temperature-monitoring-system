#Dashboard
import matplotlib.pyplot as plt

class Dashboard:
    def __init__(self):
        plt.ion()
        self.figure, self.ax = plt.subplots()
    #plotting temp
    def update_graph(self, data_list, threshold=35.0):
        print("Current data list:", data_list)
        self.ax.clear()#clears plots
        self.ax.plot(data_list, label="Temperature", color="blue")#sets colours
        self.ax.axhline(y=threshold, color="red", linestyle="--", label="Threshold")#threshhold line
        self.ax.set_title("Temperature Monitoring")#title
        self.ax.set_xlabel("Time")#x axis
        self.ax.set_ylabel("Temperature")#y axis
        self.ax.legend()
        plt.pause(0.1)
        
        
        
