import numpy as np
import math
import matplotlib.pyplot as plt
g=9.8
dt = 0.001
#drag coefficient for a sphere is 0.4
theta = float(input("Enter the value of theta in degrees: "))
theta_radians = math.radians(theta)
cos_theta = math.cos(theta_radians)
sin_theta = math.sin(theta_radians)
v = float(input("Enter intial velocity"))
p = float(input("enter density of air"))
A = float(input("enter area of ball"))
s=float(input("enter mass of ball"))
cf=float(input("enter dragforce coefficient"))
l=[]
t=0
x = 0
y = 0
vy = v * sin_theta
vx = v * cos_theta
while y>=0:
    #by eulers form
    m=vx**2
    n=vy**2
    k=(m+n)**0.5
    ax = (-0.5 * cf * vx * k * p * A)/s
    ay = -g - (0.5 * cf * vy * k * p * A)/s
    vy = vy + (ay * dt)
    vx = vx + (ax * dt)
    x += vx * dt
    y += vy * dt
    j=[ax,ay,vx,vy,x,y,t]
    l.append(j)
    t=t+dt

l=np.array(l)
print(l)
print(l.shape)
xval=l[:,4]
yval=l[:,5]
plt.plot(xval, yval)   # plot y vs x
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.title("Projectile Trajectory")
plt.grid(True)
plt.show()
