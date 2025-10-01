import numpy as np

def dot (ax,ay,az,bx,by,bz):
    A = np.array([[ax,ay,az]])
    B = np.array([[bx,by,bz]])
    D = np.dot(FA@(np.transpose(FB)),np.dot(A,np.transpose(B)))
    print(D)
    print(A)
    print(B)

dot(2,2,0,-1,2,1,1,1,1,1,1,1)  
