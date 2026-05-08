import matplotlib.pyplot as plt
import numpy as np
#loading data and computing STD, mean of US sensor
data = np.loadtxt('lab2-starter-code/data_analysis/us_sensor-10cm-Horizontal.csv')
mean = np.mean(data)
std = np.std(data)
min_value = min(data)
max_value = max(data)
print("Mean:", mean)
print("Standard Deviation:", std)
print("Min:", min_value)
print("Max:", max_value)

