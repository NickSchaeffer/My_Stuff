
# AERO 351
## Sample ODE file
## Class
from scipy.integrate import solve_ivp

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# Define position and velocity in km and km/s
R0 = [3207,5459,2714] #km
V0 = [-6.532,0.7835,6.142] #km/s
#Y0 = R0 + V0 # making the initial vector
# another way
Y0 = np.concatenate((R0, V0))
#define time
T0start = 0
TFINAL =5*3600
TSPAN = [T0start,TFINAL]
mu_earth = 398600 # Earth's gravitational constant [km3/s2]
def twobody(t,y,mu_earth):
    """
Two Body function returns the derivative of the state space variables.
INPUTS:
--- t ---
A scalar time value.
--- y ---
A 6x1 array of the state space of a particle in 3D space
OUTPUTS:
--- ydot ---
The derivative of y for the two-body problem
"""
    _ = t #unused variable
    r_mag = np.sqrt(y[0]**2 + y[1]**2 + y[2]**2) # position magnitude
    y_dot = [0]*6 # initialize the vector
    y_dot[0] = y[3]
    y_dot[1] = y[4]
    y_dot[2] = y[5]
    y_dot[3] = (-mu_earth/(r_mag**3))*y[0]
    y_dot[4] = (-mu_earth/(r_mag**3))*y[1]
    y_dot[5] = (-mu_earth/(r_mag**3))*y[2]
    return y_dot



solution = solve_ivp(twobody,TSPAN,Y0, rtol=1e-8, atol=1e-8,args=(mu_earth,))

                     
fig=plt.figure(1)
ax = fig.add_subplot(111,projection='3d')
ax.plot3D(solution.y[0],solution.y[1],solution.y[2])
ax.scatter(solution.y[0][0], solution.y[1][0], solution.y[2][0], \
            color='green', s=50, label='Start')
ax.scatter(solution.y[0][-1], solution.y[1][-1], solution.y[2][-1], \
         color='red', s=50, label='End')
# Add the legend
ax.legend(loc='best', ncol=1)

# Add labels and title to the plot
ax.set_xlabel('X (km)')
ax.set_ylabel('Y (km)')
ax.set_zlabel('Z (km)')
plt.title('Orbit Propagation')
plt.show()