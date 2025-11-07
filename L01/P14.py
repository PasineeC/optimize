
def rain_water(area, density, duration):
    
    rainfall = density * duration
    total_water = rainfall * area * 1600
    
    return total_water

if __name__ == '__main__':
    area = input('Area name:')
    print('{}: rain water = {:,.2f} L'.format(area, rain_water(
        float(input('Size of the area (in rai):')),
        float(input('The area rain density (in mm/h):')),
        float(input('The number of raining hours:'))
    )))