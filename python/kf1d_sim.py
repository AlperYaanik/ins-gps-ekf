import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)

T_END = 600 # time (s)
DT = 1 # step (s)
t = np.arange(0,T_END,DT)

HEATING_RATE = 0.1 #temperature step (°c/s)
TEMP_SIGMA = 0.05 # temperature standart deviation
temperature = np.zeros(len(t))
temperature[0] = 20
NOISE_SIGMA = 2 # noise standart deviation
temperature_measurement = np.zeros(len(t))
temperature_measurement[0] = temperature[0] + NOISE_SIGMA * rng.normal()
for i in range(1, len(t)):
    temperature[i] = temperature[i-1] + HEATING_RATE * DT + TEMP_SIGMA * rng.normal()
    temperature_measurement[i] = temperature[i] + NOISE_SIGMA * rng.normal()

RMSE  = np.sqrt(np.mean((temperature_measurement-temperature)**2))
print(f'Raw RMSE: {RMSE:.2f} °C')

plt.figure(figsize=(10,5))
plt.plot(t,temperature, '-', linewidth=2, label="True Temperature")
plt.plot(t, temperature_measurement, '.', markersize=3, alpha=0.5, label = "Measurements")
plt.xlabel("Time(s)")
plt.ylabel("Temperature (°C)")
plt.title(f"Simulated temperature and noisy measurements (Raw RMSE = {RMSE:.2f} °C)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()




