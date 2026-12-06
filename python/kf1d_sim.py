import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)

T_END = 600 # time (s)
DT = 1 # step (s)
t = np.arange(0,T_END,DT)
HEATER_OFF_TIME = 300 
HEATING_RATE = 0.1 # temperature step (°C/s)
TEMP_SIGMA = 0.05 # temperature standard deviation
Q = TEMP_SIGMA ** 2 # temperature variance
TEMP_INITIAL = 20 # initial temperature (°C)
temperature = np.zeros(len(t))
temperature[0] = TEMP_INITIAL
NOISE_SIGMA = 2 # noise standard deviation
R = NOISE_SIGMA ** 2 # sensor variance 

temperature_measurement = np.zeros(len(t))
temperature_measurement[0] = temperature[0] + NOISE_SIGMA * rng.normal()




for i in range(1, HEATER_OFF_TIME):
    temperature[i] = temperature[i-1] + HEATING_RATE * DT + TEMP_SIGMA * rng.normal()
    temperature_measurement[i] = temperature[i] + NOISE_SIGMA * rng.normal()
for i in range(HEATER_OFF_TIME,len(t)):
    temperature[i] = temperature[i-1] + TEMP_SIGMA * rng.normal()
    temperature_measurement[i] = temperature[i] + NOISE_SIGMA * rng.normal()
   
def kalman_1d(z,u,Q,R,x0,p0):
  



    P_est = np.zeros(len(z))
    P_est[0] = p0
    
    x_est = np.zeros(len(z)) 
    x_est[0] = x0    
    x_pred = np.zeros(len(z))
    x_pred[0] = x0

    P_pred = np.zeros(len(z))
    P_pred[0] = p0

    K_est = np.zeros(len(z))
    K_est[0] = P_pred[0]/(P_pred[0]+R) 

    for i in range(1,len(z)):
        
        x_pred[i]= x_est[i-1] + u
        P_pred[i] = P_est[i -1] + Q
        
        K_est[i] = P_pred[i]/ (P_pred[i] + R)
       
        x_est[i]= x_pred[i] + K_est[i] * (z[i]- x_pred[i])
        P_est[i] = (1-K_est[i])*P_pred[i]
       

        

    return x_est,P_est,K_est

x_small,P_small,K_small=kalman_1d(temperature_measurement,HEATING_RATE*DT,Q*0.01,R,temperature_measurement[0],R)
x_true,P_true,K_true=kalman_1d(temperature_measurement,HEATING_RATE*DT,Q,R,temperature_measurement[0],R)
x_large,P_large, K_large = kalman_1d(temperature_measurement,HEATING_RATE*DT,Q*100,R,temperature_measurement[0],R)

def rmse(est, true):
    return np.sqrt(np.mean((est - true) ** 2))

k = HEATER_OFF_TIME  # index = second, because DT = 1
print(f"{'':12s}{'before':>10s}{'after':>10s}{'total':>10s}")
for name, x in [("Raw", temperature_measurement), ("Q x 0.01", x_small),
                ("Q (true)", x_true), ("Q x 100", x_large)]:
    print(f"{name:12s}{rmse(x[:k], temperature[:k]):10.2f}"
          f"{rmse(x[k:], temperature[k:]):10.2f}{rmse(x, temperature):10.2f}")

plt.figure(figsize=(10, 5))
plt.plot(t, temperature_measurement, '.', markersize=3, alpha=0.3, label="Measurements")
plt.plot(t, temperature, 'k-', linewidth=2, label="True temperature")
plt.plot(t, x_small, label="Q x 0.01")
plt.plot(t, x_true, label="Q (true)")
plt.plot(t, x_large, label="Q x 100")
plt.axvline(HEATER_OFF_TIME, color='gray', linestyle='--', label="Heater off")
plt.xlabel("Time (s)")
plt.ylabel("Temperature (°C)")
plt.title("Effect of Q under model mismatch")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()




