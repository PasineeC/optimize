
def tennis_service(ball_speed, court_length, ball_weight):

    initial_speed = 0
    final_speed = ball_speed * (5 / 18)
    time = 2 * court_length / final_speed
    mass = ball_weight / 1000
    
    acceleration = (final_speed - initial_speed) / time
    displacement = (initial_speed + 0.5) * acceleration * (time ** 2)
    force = mass * acceleration
    
    Ej = force * displacement
    Ecal = Ej / 4.184

    return time, Ej, Ecal

if __name__ == '__main__':
    print('Time = %.4f s. Energy = %.2f J = %.2f cal'%tennis_service(
        int(input('Enter the ball speed (km/h):')),
        float(input('Enter the court length (m):')),
        float(input('Enter the ball weight (g):'))))