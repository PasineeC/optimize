angle = float(input("Angle (degree): "))
distance = float(input("Distance (km): "))

circumference = 360 * distance / angle

report = 'Eratosthenes: "the earth circumference is about {:,.1f} km."'
print(report.format(circumference))