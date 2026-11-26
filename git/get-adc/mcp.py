import RPi.GPIO as GPIO
import smbus
import time
from adc_plot import plot_voltage_vs_time
from mcp3021_driver import MCP3021

adc = MCP3021(dynamic_range = 5)

voltages = []
times = []

duration = 5

try:
    start_t = time.time()
    while(time.time - start_t < duration):
        append.voltages(adc.get_voltage())
        append.times(time.time - start_t)
        time.sleep(0.1)
    adc_plot.plot_voltage_vs_time(times, voltages, adc.dynamic_range)

finally:
    adc.deinit()