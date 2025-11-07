import numpy as np

def marrange(array1, array2):
    arr = np.empty((array1.shape[0], array2.shape[0]))

    for i in range(array1.shape[0]):
        for j in range(array2.shape[0] ): 
            arr[i][j] = array1[i][0] * array2[j][0]

    return arr

if __name__ == '__main__':
 X = np.array([1, 2, 3]).reshape((-1,1))
 Y = np.array([0.5, 1, 5, 10]).reshape((-1,1))
 Z = marrange(X, Y) 
