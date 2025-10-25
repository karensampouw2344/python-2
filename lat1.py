# Creating an animated floating/pulsing heart with matplotlib
from matplotlib import pyplot as plt, animation
import numpy as np
from IPython.display import HTML

# Parametric heart curve (classic)
t = np.linspace(0, 2*np.pi, 400)
x = 16 * np.sin(t)**3
y = 13 * np.cos(t) - 5 * np.cos(2*t) - 2 * np.cos(3*t) - np.cos(4*t)

# Normalize to make size reasonable
x = x / 20.0
y = y / 20.0

fig, ax = plt.subplots(figsize=(5,5))
ax.set_aspect('equal')
ax.axis('off')  # hide axes

# initial heart patch (filled polygon)
heart_patch = ax.fill(x, y)[0]

# animation function: pulse (scale) + float (translate in y) + slight rotate
def animate(frame):
    # frame goes 0..frames-1
    t = frame / 10.0
    scale = 1.0 + 0.08 * np.sin(2 * np.pi * t * 0.8)  # pulsing factor
    dy = 0.08 * np.sin(2 * np.pi * t * 0.4)           # up/down floating
    theta = 0.06 * np.sin(2 * np.pi * t * 0.3)        # small rotation angle in radians

    # rotation matrix
    cos_t = np.cos(theta)
    sin_t = np.sin(theta)
    xr = cos_t * x - sin_t * y
    yr = sin_t * x + cos_t * y

    xr = xr * scale
    yr = yr * scale + dy

    heart_patch.set_xy(np.column_stack([xr, yr]))
    return (heart_patch,)

# Create animation
frames = 200
anim = animation.FuncAnimation(fig, animate, frames=frames, interval=40, blit=True)

# Display as HTML5 video within notebook
HTML(anim.to_jshtml())
