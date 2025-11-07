import numpy as np

class Face:
 def __init__(self, A, B, C, col=(128,128,128)):
    '''
    A, B, C are vertices of the face,
    in order of counter clockwise to the out normal vector.
    Each vertex is a np.array of shape (3,).
    '''
    self.A = A
    self.B = B
    self.C = C
    self.color = col
    self.normal = np.cross(self.B - self.A, self.C - self.A)
    self.normal = self.normal / np.linalg.norm(self.normal)

 def ray(self, O, V):
    k = self.normal.T @ self.A
    t = (k - (self.normal.T @ O))/(self.normal.T @ (V - O))
    Q = O + t*(V - O)

    def same_side(P1, P2, A, B):
            cp1 = np.cross(B - A, P1 - A)
            cp2 = np.cross(B - A, P2 - A)
            return np.dot(cp1, cp2) >= 0

    if (same_side(Q, self.C, self.A, self.B) and
        same_side(Q, self.A, self.B, self.C) and
        same_side(Q, self.B, self.C, self.A)):
        return t
    else:
        return np.inf

if __name__ == '__main__':
 f1 = Face(np.array((0, 20, 80)),
        np.array((-20, -10, 80)),
        np.array((20, -10, 80)),
        (240, 200, 100))
        
 O = np.array((0,0,0)) 
 V1 = np.array((-40, 0, 50))
 t = f1.ray(O, V1)
 print('t = {:.3f}'.format(t))
 
 V2 = np.array((0, 0, 50))
 t = f1.ray(O, V2)
 print('t = {:.3f}'.format(t)) 