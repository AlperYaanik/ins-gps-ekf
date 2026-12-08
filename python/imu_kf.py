import numpy as np
import matplotlib.pyplot as plt

from kf import kalman_attitude

rng = np.random.default_rng(42)

FS = 100 # Hz
DT = 1 / FS # s
T_END = 600 # s
BIAS0 = 0.01 # °/s
NOISE_SIGMA = 0.05 # °/s
RW_SIGMA = 0.002 # °/s/√s
N = int(T_END * FS)
Z_SIGMA = 1.0 # °
R = Z_SIGMA ** 2
Q = np.diag([(NOISE_SIGMA * DT) ** 2, (RW_SIGMA ** 2) * DT])

t= np.arange(N) * DT
true_angle = 20 * np.sin(2 * np.pi * 0.05 * t) # (°)
true_rate = 20 * 2 * np.pi * 0.05 * np.cos(2 * np.pi * 0.05 * t) # (°/s)

noise = NOISE_SIGMA * rng.normal(size=N)

bias_const = np.full(N, BIAS0)

bias_rw = np.cumsum(RW_SIGMA * np.sqrt(DT) * rng.normal(size=N))

gyro_meas = true_rate + bias_const + bias_rw + noise

z = true_angle + Z_SIGMA * rng.normal(size=N)

angle_gyro = true_angle[0] + np.cumsum(gyro_meas) * DT
X0 = [[z[0]], [0.0]]
P0 = np.diag([R, 1.0])

x_est = kalman_attitude(z,gyro_meas, DT, Q, R, X0, P0)

angle_noise = np.cumsum(noise) * DT
angle_bias = np.cumsum(bias_const) * DT
angle_rw = np.cumsum(bias_rw) * DT
angle_total = np.cumsum(gyro_meas) * DT

print(f"Final random-walk angle: angle rw:{angle_rw[-1]:.2f}°")
print(f"Final total angle error: angle total:{angle_total[-1]:.2f}°")

angle_estimate_rmse = np.sqrt(np.mean((x_est[:, 0, 0] - true_angle) ** 2))
print(f"Angle estimate RMSE: {angle_estimate_rmse:.2f}°")


bias_total = bias_const + bias_rw
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)
ax1.plot(t, z, '.', markersize=2, alpha=0.3, label="Angle reference (noisy)")
ax1.plot(t, angle_gyro, label="Gyro integration (drifts)")
ax1.plot(t, true_angle, 'k-', linewidth=2, label="True angle")
ax1.plot(t, x_est[:, 0, 0], label="Kalman estimate")
ax1.set_ylabel("Angle (°)")
ax1.legend()
ax1.grid(True)
ax2.plot(t, bias_total, 'k-', linewidth=2, label="True bias")
ax2.plot(t, x_est[:, 1, 0], label="Estimated bias")
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Gyro bias (°/s)")
ax2.legend()
ax2.grid(True)
plt.tight_layout()
plt.show()