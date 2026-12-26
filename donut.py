import numpy as np
import matplotlib.pyplot as plt


t1 = np.linspace(0, 2*np.pi, 40)    
t2 = np.linspace(0, 2*np.pi, 20)   

T1, T2 = np.meshgrid(t1, t2)


R = 2   
r = 1    
D = R + r * np.cos(T2)    
Z = r * np.sin(T2)        
X = D * np.cos(T1)
Y = D * np.sin(T1)

ax = plt.figure().add_subplot(projection='3d')
ax.plot_surface(X, Y, Z)
ax.set_aspect('equal')
plt.show()
