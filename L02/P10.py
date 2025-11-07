def sailor_mate(wind_clock, boat_clock):
    # Helper: convert clock "h:mm" to degrees
    def clock_to_deg(clock_str):
        hour, minute = map(int, clock_str.split(':'))
        deg = (hour % 12) * 30 + minute * 0.5
        return deg

    # Convert both to degrees
    wind_deg = clock_to_deg(wind_clock)
    boat_deg = clock_to_deg(boat_clock)

    # Normalize boat relative to wind (0° = wind direction)
    relative = (boat_deg - wind_deg) % 360
    if relative > 180:
        relative -= 360  # Convert to -180..180
    abs_rel = abs(relative)
    # print(abs_rel)

    # Determine strategy
    if abs_rel == 0:
        return "run"
    elif 0 < abs_rel < 90:
        return ("starboard " if relative > 0 else "port ") + "broad reach"
    elif abs_rel == 90:
        return ("starboard " if relative > 0 else "port ") + "beam reach"
    elif 90 < abs_rel < 135:
        return ("starboard " if relative > 0 else "port ") + "close hauled"
    elif 135 <= abs_rel <= 180:
        return "tacking"
    else:
        return "Unknown strategy"

# r = sailor_mate("9:00", "12:00")
# print("9:00", "12:00", r)
# ticks = ["12:00","1:30","1:31","2:59","3:00", \
#          "3:01","5:59","6:00","6:01","8:59", "9:00","9:01", \
#          "10:29","10:30"]

# for b in ticks:
#     r = sailor_mate("6:00", b) 
#     print("6:00", b, r)


