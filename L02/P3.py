def survive_mars(planting_area_sqm, soil_depth_cm):
    soil_depth_m = soil_depth_cm / 100.0
    soil_volume_cubic_m = planting_area_sqm * soil_depth_m
    water_required_liters = soil_volume_cubic_m * 40

    return water_required_liters


# w = survive_mars(126, 30)
# print('water', w, 'L')
# w = survive_mars(150, 40)
# print('water', w, 'L')
# w = survive_mars(100, 35)
# print('water', w, 'L')