import numpy as np

def cross (ax,ay,az,bx,by,bz,x1,y1,z1,x2,y2,z2 ):
    A = np.array([[ax,ay,az]])
    B = np.array([[bx,by,bz]])
    FA = np.array([[x1,y1,z1]])
    FB = np.array([[x2,y2,z2]])
    D = np.cross(np.dot(A,np.transpose(FA)),np.dot(FB,np.transpose(B)))
    print(D)
    print(A)
    print(B)
    print(FA)
    print(FB)

cross(2,2,0,-1,2,0,1,1,1,4,1,1)  