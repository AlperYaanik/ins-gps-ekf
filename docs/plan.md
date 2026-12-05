# Project Plan

| Phase | Done When|
|---|---|
| 0 | Repo has the folder structure, README with roadmap table, this plan and an MIT licence. |
| 1 | 1D Kalman filter RMSE is lower than raw measurement RMSE on simulated data, and IMU bias/random walk are simulated and plotted. |
| 2 | MPU6050 WHO_AM_I reads 0x68, IMU data is sampled at a fixed 100 Hz, GPS position is parsed from NMEA, and both streams are logged and plotted in Python. | 
| 3 | Roll/pitch error of the EKF stays below 2° against a reference on logged data, and the filter runs in real time on the F401. |
| 4 | Fused position error is lower than GPS-only error on logged data, and the embedded EKF runs in real time. |
| 5 | Position drift during a 30 s simulated GPS outage is reported, and NEES stays within the 95% confidence bounds. | 
