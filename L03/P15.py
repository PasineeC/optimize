pm = float(input('PM2.5: '))
AQI = ''

if pm <= 12.0:
    AQI = 'Good'
elif pm <= 35.4:
    AQI = 'Moderate'
elif pm <= 55.4:
    AQI = 'Unhealthy for Sensitive Groups'
elif pm <= 150.4:
    AQI = 'Unhealthy'
elif pm <= 250.4:
    AQI = 'Very Unhealthy'
elif pm <= 500:
    AQI = 'Hazardous'
else:
    AQI = 'Error'
print('AQI: ' + AQI)