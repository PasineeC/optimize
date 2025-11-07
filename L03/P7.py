import math
def Hipparchus(d, theta):
    theta_rad1 = math.radians(theta)
    theta_rad2 = math.radians(theta - 0.01)
    theta_rad3 = math.radians(theta + 0.01)

    D1 = (d/2) * (math.tan(theta_rad1))
    D2 = (d/2) * (math.tan(theta_rad2))
    D3 = (d/2) * (math.tan(theta_rad3))

    D = sorted([D2, D3])

    return D1, D[0], D[1]

def Aristarchus(d, theta):
    theta_rad1 = math.radians(theta)
    theta_rad2 = math.radians(theta - 0.01)
    theta_rad3 = math.radians(theta + 0.01)

    D1 = d/(math.tan(theta_rad1))
    D2 = d/(math.tan(theta_rad2))
    D3 = d/(math.tan(theta_rad3))

    D = sorted([D2, D3])

    return D1, D[0], D[1]

if __name__ == '__main__':
    res = Hipparchus(400, 89.97)
    print('Hipparchus: {:,.2f} km; [{:.0f} , {:.0f}] if 0.01 deg off'.format(*res)) 
    
    res = Aristarchus(381972, 0.15) 
    print('Aristarchus: {:,.2f} km; [{:.0f} , {:.0f}] if 0.01 deg off'.format(*res))

