import numpy as np
def principal_rot_mat(phi_deg,theta_deg,psi_deg): #input angles in degrees
    phi = np.deg2rad(phi_deg)
    theta = np.deg2rad(theta_deg)
    psi = np.deg2rad(psi_deg)
    Z = np.array([
        [np.cos(psi), np.sin(psi),0],
        [-np.sin(psi),np.cos(psi),0],
        [0,0,1]
        ])
    Y = np.array([
        [np.cos(theta), 0,-np.sin(theta)],
        [0,1,0],
        [np.sin(theta),0,np.cos(theta)]
        ])
    X = np.array([
        [1,0,0],
        [0,np.cos(phi),np.sin(phi)],
        [0,-np.sin(phi),np.cos(phi)]
        ])
    C = X@Y@Z #3-2-1 rotation 
    return C

C = principal_rot_mat(2,-1,40)
#print(C)

Rb = np.transpose(np.array([.1,-.2,.95]))
RLVLH = Rb@C
print(RLVLH)