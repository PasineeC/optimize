density = input('Fuel density (in kg/L): ')
calorific = input('Calorific value (in MJ/kg): ')
barrel_liters = 158.987
energy_volume_L = float(density) * float(calorific) 
energy_volume_B = energy_volume_L * barrel_liters

print('This fuel has energy per volume of %.2f MJ/L.'%energy_volume_L)
print('That is %.2f MJ/bbl.'%energy_volume_B)