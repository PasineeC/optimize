import math

def calc_energy(mass, final_speed, time_interval):

    initial_speed = 0
    time = time_interval
    
    acceleration = (final_speed - initial_speed) / time
    force = mass * acceleration
    displacement = (initial_speed + 0.5) * acceleration * (time ** 2)
    
    E = force * displacement
    d = displacement

    return E, d

if __name__ == '__main__':

    g = lambda f: f(float(input('object mass:')),
                    float(input('target speed:')),
                    float(input('time spent:')))
    print("Energy = %.2f J. Distance = %.2f m."%g(calc_energy))


