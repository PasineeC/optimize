import numpy as np
import math

def normalize(arr):
    v_size = np.linalg.norm(arr) 
    new_array = arr / v_size
    return new_array

if __name__ == '__main__':
 v = np.array([3, 4])
 u = normalize(v)
 print('u =', u)
 print('u.T @ v =', u.T @ v)
 print('size u=', np.sqrt(u[0]**2 + u[1]**2))

 v = np.array([3, 4, 2])
 u = normalize(v)
 print('u =', u)
 print('u.T @ v =', u.T @ v)
 print('size u=', np.sqrt(u[0]**2 + u[1]**2 + u[2]**2))
 
 v = np.array([3, 4, 2, 5])
 u = normalize(v)
 print('u =', u)
 print('u.T @ v =', u.T @ v)
 print('size u=', np.sqrt(u[0]**2 + u[1]**2 + u[2]**2 + u[3]**2)) 