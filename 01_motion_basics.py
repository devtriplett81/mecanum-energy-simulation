import numpy as np
import matplotlib.pyplot as plt

# All quantities use meters and seconds.
dt = 0.01
duration = 5.0
speed = 0.10

steps = int(round(duration / dt))
time = np.arange(steps + 1) * dt
position = np.zeros(steps + 1)

# Update position using the distance traveled each time step.
for k in range(steps):
    position[k + 1] = position[k] + speed * dt

expected = speed * time

print(f"Final position: {position[-1]:.3f} m")
print(f"Expected:       {expected[-1]:.3f} m")

assert np.allclose(position, expected)

plt.plot(time, position, label="Step-by-step calculation")
plt.plot(time, expected, "--", label="Analytical: x = vt")
plt.xlabel("Time (s)")
plt.ylabel("Position (m)")
plt.title("Constant-speed motion")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()