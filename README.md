# ins-gps-ekf

A loosely coupled INS/GPS Extended Kalman Filter that estimates position, velocity and attitude by fusing a low-cost IMU with GPS, running on bare-metal STM32 microcontrollers.
The goal is to show the full chain from estimation theory (validated in Python) to register-level embedded implemention, including filter consistency tests (NEES) under GPS outages.

## Hardware
- STM32F103: sensor drivers, registered-level C, bare-metal toolchain (arm-none-eabi-gcc, make, OpenOCD, ST-link)
- STM32F401 (with FPU): embedded filter
- IMU: MPU6050 (3-axis accelerometer + 3-axis gyroscope, no magnetometer). 
- GPS: u-blox NEO-8MN / NEO-6M (UART - NMEA). 

## Roadmap
| Phase | Description | Status |
|---|---|---|
| 0 | Repository structure and project plan | In progress |
| 1 | Kalman filter fundamentals in Pyhton(1D KF, constant velocity model, IMU noise model) | Planned |
| 2 | STM32F103 drivers: I2C IMU, UART GPS NMEA parser, fixed-rate sampling, data logging | Planned |
| 3 | Attitude estimation: complementary filter, then EKF (Python, then F401) | Planned |
| 4 | Loosely coupled INS/GPS EKF (Python on logged data, then embedded) | Planned |
| 5 | GPS outage scenarios and NEES consistency tests | Planned |

## References
- D. Simon, *Optimal State Estimation*
- R. Beard & T. McLain, *Small Unmanned Aircraft*
- P. Groves, *Principles of GNSS, Inertial, and Multisensor Integrated Navigation Systems*

## Licence 
MIT 