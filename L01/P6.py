import math

CD = float(input('CD: '))
CL = float(input('CL: '))
rho = float(input('air density: '))
A = float(input('cross-section area: '))
S = float(input('wing area: '))
m = float(input('plane weight: '))

g = 9.8
weight = m * g
v2 = weight/(CL * 0.5 * rho * S)
drag = CD * 0.5 * rho * v2 * A

power = drag * math.sqrt(v2)
hp = power * 0.00136 

report = "power = {:,.2f} W. = {:,.2f} hp."
print(report.format(power, hp))