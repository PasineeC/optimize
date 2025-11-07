waste = float(input('Waste: '))
cap = float(input('Cap: '))

total_waste = waste * 70*(10**6)
landfill = total_waste / cap / 1600
annual_land = landfill * 365
print('Total waste= %.2f' %total_waste)
print('Landfill= %.2f' %landfill)
print('Annual land= %.2f' %annual_land)