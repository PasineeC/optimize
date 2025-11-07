import math
x = float(input('x: '))
M = int(input('M: '))
s = 0

for i in range(M + 1):
    s += (x ** i) / math.factorial(i)
print('s = {:.5f}'.format(s))