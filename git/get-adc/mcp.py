import time
import adc_plot
from mcp3021_driver import MCP3021

adc = MCP3021(dynamic_range = 5)

voltages = []
times = []

duration = 3.0

try:
    start_t = time.time()
    while(time.time() - start_t < duration):
        voltages.append(adc.get_voltage())
        times.append(time.time() - start_t)
        time.sleep(0.1)
    adc_plot.plot_voltage_vs_time(times, voltages, adc.dynamic_range)
    adc_plot.plot_sampling_period_hist(times)

finally:
    adc.deinit()