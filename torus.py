import numpy as np
import matplotlib.pyplot as plt

l1 = float(input("Enter the length of the first link of the arm: "))
l2 = float(input("Enter the length of the second link of the arm: "))
th1 = float(input("Enter the angle of the first joint of the arm (in degrees): "))
th2 = float(input("Enter the angle of the second joint of the arm (in degrees): "))
t1_rad = np.radians(th1)
t2_rad = np.radians(th2)

elbowx= l1 * np.cos(t1_rad)
elbowy= l1 * np.sin(t1_rad)
tipx= elbowx + l2 * np.cos(t1_rad + t2_rad)
tipy= elbowy + l2 * np.sin(t1_rad + t2_rad)

xs=[0, elbowx, tipx]
ys=[0, elbowy, tipy]
plt.plot(xs, ys, marker='o')
plt.gca().set_aspect('equal')
plt.xlim(-(l1+l2), (l1+l2))
plt.ylim(-(l1+l2), (l1+l2))
plt.grid(True)

R=2
r=1
d = R + r * np.cos(t2_rad)
z = r * np.sin(t2_rad)
x = d * np.cos(t1_rad)
y= d * np.sin(t1_rad)



print(l1, l2, t1_rad, t2_rad)
print(round(elbowx, 3), round(elbowy, 3))
print(round(tipx, 3), round(tipy, 3))
print(round(x, 3), round(y, 3), round(z, 3))
plt.show()
