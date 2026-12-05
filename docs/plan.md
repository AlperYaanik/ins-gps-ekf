Faz 0 - Repo structure and plan.
Faz 1 - Basic Estimation in Python: 1 Dimention Kalman Filter (Kalman RMSE value lower than raw record RMSE), constant velocity model, IMU noise model (YAW, random drift).
Faz 2 - F103 registers: register level I2C, Reading IMU identification register, raw data and unit conversion, calibration. GPS NMEA parsing using UART(via my own ring buffer). Sampling at constant velocity by my own timer. Sending Data to computer using UART and illustrate in Python.
Faz 3 - Attitude Estimation: First, complementary filter, then EKF. First, upon unrecorded data in Python, then in F401.
Faz 4 - Loosely coupled INS/GPS EKF: First using recorded data in Python, then as embedded.
Faz 5 - GPS interruption schenario,  Filter consistency tests by NEES, graphics in README.
