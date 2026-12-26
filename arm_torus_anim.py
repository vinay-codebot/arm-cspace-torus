import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

frames = 100
turn= np.linspace(0, 2*np.pi, frames)
still= np.zeros(frames)
t1 = np.concatenate((turn, still, turn))
t2 = np.concatenate((still, turn , 3*turn))

l1 = 1.0
l2 = 0.7
R = 2
r = 1

elbowx = l1 * np.cos(t1)
elbowy = l1 * np.sin(t1)
tipx = elbowx + l2 * np.cos(t1 + t2)
tipy = elbowy + l2 * np.sin(t1 + t2)

d = R + r * np.cos(t2)
x = d * np.cos(t1)
y = d * np.sin(t1)
z = r * np.sin(t2)

T1, T2 = np.meshgrid(np.linspace(0, 2*np.pi, 40), np.linspace(0, 2*np.pi, 20))
D = R + r * np.cos(T2)
X = D * np.cos(T1)
Y = D * np.sin(T1)
Z = r * np.sin(T2)

titles = ["Only joint 1 turns: the dot goes round the ring",
          "Only joint 2 turns: the dot goes round the tube",
          "Both turn: the dot winds round the donut"]

fig = plt.figure(figsize=(11, 5))

ax1 = fig.add_subplot(1, 2, 1)
ax1.set_aspect('equal')
ax1.set_xlim(-(l1 + l2), l1 + l2)
ax1.set_ylim(-(l1 + l2), l1 + l2)
ax1.grid(True)
arm, = ax1.plot([], [], marker='o')

ax2 = fig.add_subplot(1, 2, 2, projection='3d')
ax2.plot_surface(X, Y, Z, alpha=0.2)
ax2.set_aspect('equal')
trail, = ax2.plot([], [], [], color='red')
dot, = ax2.plot([], [], [], 'o', color='red', markersize=9)


def update(i):
    start = (i // frames) * frames
    arm.set_data([0, elbowx[i], tipx[i]], [0, elbowy[i], tipy[i]])
    trail.set_data(x[start:i+1], y[start:i+1])
    trail.set_3d_properties(z[start:i+1])
    dot.set_data([x[i]], [y[i]])
    dot.set_3d_properties([z[i]])
    ax1.set_title(f"θ1 = {np.degrees(t1[i]):.0f}°   θ2 = {np.degrees(t2[i]) % 360:.0f}°")
    fig.suptitle(titles[i // frames])
    return arm, trail, dot


ani = FuncAnimation(fig, update, frames=3*frames, interval=30)
plt.show()

