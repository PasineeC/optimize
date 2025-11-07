R = int(input('R Channel[0-255]:'))
G = int(input('G Channel[0-255]:'))
B = int(input('B Channel[0-255]:'))

Y = (0.2126 * R) + (0.7152 * G) + (0.0722 * B)

print("Y = %d" % (Y))