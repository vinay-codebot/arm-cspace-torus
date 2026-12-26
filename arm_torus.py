import numpy as np
import matplotlib.pyplot as plt

l1 = 1.0
l2 = 0.7
R = 2
r = 1

th1 = float(input("Joint 1 angle (degrees): "))
th2 = float(input("Joint 2 angle (degrees): "))
t1_rad = np.radians(th1)
t2_rad = np.radians(th2)

elbowx = l1 * np.cos(t1_rad)
elbowy = l1 * np.sin(t1_rad)
tipx = elbowx + l2 * np.cos(t1_rad + t2_rad)
tipy = elbowy + l2 * np.sin(t1_rad + t2_rad)

T1, T2 = np.meshgrid(np.linspace(0, 2*np.pi, 40), np.linspace(0, 2*np.pi, 20))
D = R + r * np.cos(T2)
X = D * np.cos(T1)
Y = D * np.sin(T1)
Z = r * np.sin(T2)

d = R + r * np.cos(t2_rad)
x = d * np.cos(t1_rad)
y = d * np.sin(t1_rad)
z = r * np.sin(t2_rad)

fig = plt.figure(figsize=(11, 5))

ax1 = fig.add_subplot(1, 2, 1)
ax1.plot([0, elbowx, tipx], [0, elbowy, tipy], marker='o')
ax1.set_aspect('equal')
ax1.set_xlim(-(l1 + l2), l1 + l2)
ax1.set_ylim(-(l1 + l2), l1 + l2)
ax1.grid(True)
ax1.set_title("Arm")

ax2 = fig.add_subplot(1, 2, 2, projection='3d')
ax2.plot_surface(X, Y, Z, alpha=0.3)
ax2.scatter(x, y, z, color='red', s=80)
ax2.set_aspect('equal')
ax2.set_title("C-space (torus)")

plt.show()
