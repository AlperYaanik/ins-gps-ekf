import numpy as np
import matplotlib.pyplot as plt

from kf import kalman_cv,kalman_1d

rng = np.random.default_rng(42)

# --- Simulation constants ---
T_END = 600 # time (s)
DT = 1 # step (s)
t = np.arange(0,T_END,DT) 
HEATER_OFF_TIME = 300 #heater turns off at this second
HEATING_RATE = 0.1 # temperature rise while heater is on (°C/s)
STILL_RATE = 0.0 # temperature rise while heater is off (°C/s)
TEMP_SIGMA = 0.05 # process noise standard deviation
NOISE_SIGMA = 2 # sensor noise standard deviation
TEMP_INITIAL = 20 # initial temperature (°C)

Q = TEMP_SIGMA ** 2 # process noise variance
R = NOISE_SIGMA ** 2 # sensor noise variance 

# --- True heating rate(known only to the simulation) ---
true_rate = np.zeros(len(t))
true_rate[:HEATER_OFF_TIME] = HEATING_RATE #first part: heater on
true_rate[HEATER_OFF_TIME:] = STILL_RATE #second part: heater off

# --- True temperature and noisy measurements ---
temperature = np.zeros(len(t))
temperature[0] = TEMP_INITIAL
temperature_measurement = np.zeros(len(t))
temperature_measurement[0] = temperature[0] + NOISE_SIGMA * rng.normal()


for i in range(1, HEATER_OFF_TIME):
    temperature[i] = temperature[i-1] + HEATING_RATE * DT + TEMP_SIGMA * rng.normal()
    temperature_measurement[i] = temperature[i] + NOISE_SIGMA * rng.normal()
for i in range(HEATER_OFF_TIME,len(t)):
    temperature[i] = temperature[i-1] + STILL_RATE * DT + TEMP_SIGMA * rng.normal()
    temperature_measurement[i] = temperature[i] + NOISE_SIGMA * rng.normal()

# --- 1-state filters (they still assume the heater is always on) ---
u = HEATING_RATE*DT
x_small,P_small,K_small=kalman_1d(temperature_measurement,u,Q*0.01,R,temperature_measurement[0],R)
x_true,P_true,K_true=kalman_1d(temperature_measurement,u,Q,R,temperature_measurement[0],R)
x_large,P_large, K_large = kalman_1d(temperature_measurement,u,Q*100,R,temperature_measurement[0],R)

# --- 1-state filters (estimates temperature still and heating rate together) ---
P0 = np.diag([R, 1.0])
X0 = np.array([[temperature_measurement[0]],[0.0]])
Q_CV = np.diag([TEMP_SIGMA **2 , 1e-5])
x_cv = kalman_cv(temperature_measurement,DT,Q_CV,R,X0,P0)


# --- RMSE table ---
def rmse(est, true):
    return np.sqrt(np.mean((est - true) ** 2))

k = HEATER_OFF_TIME  # index = second, because DT = 1
print(f"{'':12s}{'before':>10s}{'after':>10s}{'total':>10s}")
for name, x in [("Raw", temperature_measurement), ("Q x 0.01", x_small),
                ("Q (true)", x_true), ("Q x 100", x_large),
                ("2-state KF", x_cv[:,0,0])]:
    print(f"{name:12s}{rmse(x[:k], temperature[:k]):10.2f}"
          f"{rmse(x[k:], temperature[k:]):10.2f}{rmse(x, temperature):10.2f}")


# --- Plot ---
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
ax1.plot(t, temperature_measurement, '.', markersize=3, alpha=0.3, label="Measurements")
ax1.plot(t, temperature, 'k-', linewidth=2, label="True temperature")
ax1.plot(t, x_true, label="1-state KF")
ax1.plot(t, x_cv[:, 0], label="2-state KF")
ax1.axvline(HEATER_OFF_TIME, color='gray', linestyle='--')
ax1.set_ylabel("Temperature (°C)")
ax1.legend()
ax1.grid(True)
ax2.plot(t, true_rate, 'k-', label="True rate")
ax2.plot(t, x_cv[:, 1], label="Estimated rate")
ax2.axvline(HEATER_OFF_TIME, color='gray', linestyle='--')
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Heating rate (°C/s)")
ax2.legend()
ax2.grid(True)
plt.tight_layout()
plt.show()




