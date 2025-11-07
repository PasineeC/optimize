def crop_econ(water, area, annual_yield, price):
    
    total_water = water * area
    total_yield = area * annual_yield
    total_earning = total_yield * price 
    ypw = total_yield / total_water
    epw = total_earning / total_water
    epa = total_earning / area

    return total_water, total_yield, total_earning, ypw, epw, epa



if __name__ == '__main__':

    crop_name = input('Crop:')

    water_usage = float(input('Estimated annual water consumption (L/rai):'))
    growing_area = float(input('Nation-wide growing area (rai):'))
    ypa = float(input('Average crop yield per growing area (kg/rai):'))
    wholesale_price = float(input('Estimated wholesale price (baht/kg):'))

    W, Y, E, YPW, EPW, EPA = crop_econ(water_usage, growing_area,
                                       ypa, wholesale_price)

    print()
    print(crop_name.upper(), 'over {:,.0f} rai'.format(growing_area))
    print('Total water usage: {:,.2f} ML'.format(W/1e6))
    print('Total crop yield: {:,.2f} kg or {:,.2f} ton'.format(Y, Y/1000))
    print('Total earning: {:,.2f} mil. baht'.format(E/1e6))
    print('Average crop yield per water usage: {:,.6f} kg/L'.format(YPW))
    print('Average earning per water usage: {:,.6f} baht/L'.format(EPW))
    print('Average earning per area: {:,.2f} baht/rai'.format(EPA))