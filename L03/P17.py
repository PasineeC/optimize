ratio_input = float(input('ratio: '))
sensitivity = float(input('sensitivity: '))

Year = 0
ratio = ratio_input
while( ratio > sensitivity):
    print('Year %d: ratio = '%Year, ratio)
    Year += 5730
    ratio /= 2
