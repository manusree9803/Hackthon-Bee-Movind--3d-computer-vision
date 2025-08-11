import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Given parameters
a = 10
b = 28
c = 2.667

# Time step and number of steps
dt = 0.01
num_steps = 5000  # reduced for faster animation

# Arrays to store points
xs = np.empty(num_steps)
ys = np.empty(num_steps)
zs = np.empty(num_steps)

# Initial conditions
xs[0], ys[0], zs[0] = (0., 1., 1.05)

# Loop based on given equations
for i in range(1, num_steps):
    x_dot = a * (ys[i-1] - xs[i-1])
    y_dot = b * xs[i-1] - ys[i-1] - xs[i-1] * zs[i-1]
    z_dot = xs[i-1] * ys[i-1] - c * zs[i-1]

    xs[i] = xs[i-1] + x_dot * dt
    ys[i] = ys[i-1] + y_dot * dt
    zs[i] = zs[i-1] + z_dot * dt

# Set up figure and 3D axis
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.set_xlim(min(xs), max(xs))
ax.set_ylim(min(ys), max(ys))
ax.set_zlim(min(zs), max(zs))
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("Bee Path in 3D Space")

# Plot full path (blue)
ax.plot(xs, ys, zs, lw=0.5, alpha=0.4, color='blue')

# Bee point (red)
bee, = ax.plot([], [], [], 'ro', markersize=5)

# Update function
def update(frame):
    bee.set_data([xs[frame]], [ys[frame]])
    bee.set_3d_properties([zs[frame]])
    return bee,

# Create animation
ani = FuncAnimation(fig, update, frames=num_steps, interval=1, blit=True)

plt.show()
