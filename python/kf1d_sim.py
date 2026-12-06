import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)

T_END = 600 # time (s)
DT = 1 # step (s)
t = np.arange(0,T_END,DT)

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




for i in range(1, len(t)):
    temperature[i] = temperature[i-1] + HEATING_RATE * DT + TEMP_SIGMA * rng.normal()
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
        P_pred[i] = P_est[i-1] + Q
        
        K_est[i] = P_pred[i]/ (P_pred[i] + R)
       
        x_est[i]= x_pred[i] + K_est[i] * (z[i]- x_pred[i])
        P_est[i] = (1-K_est[i])*P_pred[i]
       

        

    return x_est,P_est,K_est


x_est=np.zeros(len(t))
P_est = np.zeros(len(t))
K_est = np.zeros(len(t))

x_est,P_est,K_est=kalman_1d(temperature_measurement,HEATING_RATE*DT,Q,R,temperature_measurement[0],R)

RAW_RMSE  = np.sqrt(np.mean((temperature_measurement-temperature)**2))
print(f'Raw RMSE: {RAW_RMSE:.2f} °C')

KF_RMSE = np.sqrt(np.mean((x_est-temperature)**2))
print(f'KF RMSE: {KF_RMSE:.2f} °C')

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
ax1.plot(t, temperature_measurement, '.', markersize=3, alpha=0.4, label="Measurements")
ax1.plot(t, temperature, '-', linewidth=2, label="True temperature")
ax1.plot(t, x_est, '-', linewidth=1.5, label="Kalman estimate")
ax1.set_ylabel("Temperature (°C)")
ax1.set_title(f"1D Kalman filter (raw RMSE = {RAW_RMSE:.2f} °C, KF RMSE = {KF_RMSE:.2f} °C)")
ax1.legend()
ax1.grid(True)
ax2.plot(t, K_est, '-')
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Kalman gain K")
ax2.grid(True)
plt.tight_layout()
plt.show()




