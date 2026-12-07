import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)

FS = 100 # Hz
DT = 1 / FS # s
T_END = 600 # s
BIAS0 = 0.01 # °/s
NOISE_SIGMA = 0.05 # °/s
RW_SIGMA = 0.002 # °/s/√s
N = int(T_END * FS)

t= np.arange(N) * DT
noise = NOISE_SIGMA * rng.normal(size=N)

bias_const = np.full(N, BIAS0)

bias_rw = np.cumsum(RW_SIGMA * np.sqrt(DT) * rng.normal(size=N))

gyro_meas = noise + bias_const + bias_rw

angle_noise = np.cumsum(noise) * DT
angle_bias = np.cumsum(bias_const) * DT
angle_rw = np.cumsum(bias_rw) * DT
angle_total = np.cumsum(gyro_meas) * DT

print(f"Final noise angle: angle noise:{angle_noise[-1]:.2f}°")
print(f"Final constant-bias angle: angle bias:{angle_bias[-1]:.2f}°")
print(f"Final random-walk angle: angle rw:{angle_rw[-1]:.2f}°")
print(f"Final total angle error: angle total:{angle_total[-1]:.2f}°")


bias_total = bias_const + bias_rw
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
ax1.plot(t, gyro_meas, linewidth=0.5, label="Gyro measurement")
ax1.plot(t, bias_total, 'r-', linewidth=2, label="Bias (const + random walk)")
ax1.set_xlabel("Time (s)")
ax1.set_ylabel("Rate (°/s)")
ax1.legend()
ax1.grid(True)
ax2.loglog(t[1:], np.abs(angle_noise[1:]), label="Noise only")
ax2.loglog(t[1:], np.abs(angle_bias[1:]), label="Constant bias only")
ax2.loglog(t[1:], np.abs(angle_rw[1:]), label="Bias random walk only")
ax2.loglog(t[1:], np.abs(angle_total[1:]), 'k-', label="Total")
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("|Angle error| (°)")
ax2.legend()
ax2.grid(True, which="both")
plt.tight_layout()
plt.show()