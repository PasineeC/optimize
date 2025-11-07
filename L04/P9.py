import numpy as np
class Sphere:
 def __init__(self, C, r, col=(128,128,128)):
    self.C = C
    self.r = r
    self.color = col

#  def innerprod(self, arr1, arr2):
#     result = np.dot(arr1, arr2)
#     return result

 def ray(self, O, V):
    a = np.dot(V - O, V - O)
    b = 2 * np.dot(O - self.C, V - O)
    c = np.dot(O - self.C, O - self.C) - (self.r ** 2)
    pos_case = (b ** 2) - (4 * a * c) 

    if pos_case < 0:
        return np.inf
    elif pos_case == 0:
        t = -b/(2*a)
        return t 
    else:
        t1 = (-b + np.sqrt((b ** 2) - (4 * a * c)))/(2*a)
        t2 = (-b - np.sqrt((b ** 2) - (4 * a * c)))/(2*a)
        return min(t1, t2) 

if __name__ == '__main__':
 s1 = Sphere(np.array((0, 0, 80)), 20, (220, 180, 40))
 O = np.array((0,0,0))

 V1 = np.array((-40, 0, 50))
 t = s1.ray(O, V1)
 print('t = {:.3f}'.format(t))

 V2 = np.array((0, 0, 50))
 t = s1.ray(O, V2)
 print('t = {:.3f}'.format(t))

 V3 = np.array((10, 0, 50))
 t = s1.ray(O, V3)
 print('t = {:.3f}'.format(t)) 

 V_test = np.array([0, 0, 50.0345])
 t = s1.ray(O, V_test)
 print(t)
