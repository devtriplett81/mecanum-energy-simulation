import numpy as np
import matplotlib.pyplot as plt

dt = 0.01         # seconds per step
ramp = 2.0        # seconds to reach cruising speed or brake to rest
cruise = 6.0     # seconds at cruising speed
peak = 0.125      # m/s
duration = 2 * ramp + cruise
accel = peak / ramp  # m/s^2

time = np.arange(round(duration / dt) + 1) * dt
speed = np.zeros_like(time)
position = np.zeros_like(time)

for k, t in enumerate(time):
    if t < ramp:
        speed[k] = accel * t
    elif t < ramp + cruise:
        speed[k] = peak
    else:
        speed[k] = accel * (duration - t)

    if k > 0:
        average_speed = (speed[k - 1] + speed[k]) / 2
        position[k] = position[k - 1] + average_speed * dt

print(f"Distance:    {position[-1]:.3f} m")
print(f"Final speed: {speed[-1]:.3f} m/s")
assert np.isclose(position[-1], 1.0)
assert np.isclose(speed[-1], 0.0)

fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True)
ax1.plot(time, speed)
ax1.set(ylabel="Speed (m/s)", title="One-meter baseline command")
ax2.plot(time, position)
ax2.set(xlabel="Time (s)", ylabel="Position (m)")
for ax in (ax1, ax2):
    ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()