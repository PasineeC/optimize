def martian_botanist(sols, daily_cons, product_per_area):
    total_potato_needed = sols * daily_cons
    planting_area = total_potato_needed / product_per_area
    return planting_area

# area = martian_botanist(150, 2, 2.4)
# print('planting area:', area, 'sq. m.')

# area = martian_botanist(900, 2.5, 1.2)
# print('planting area:', area, 'sq. m.')

# area = martian_botanist(200, 2.4, 1.6)
# print('planting area:', area, 'sq. m.')

