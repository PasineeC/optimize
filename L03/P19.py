def time_int(T, f, P):
    t = (T * 60) / (f * P)
    return t 

if __name__ == '__main__':
    T = 72 # hours
    f = 50 # fps
    P = 10 # seconds
    tau = time_int(T, f, P)
    print(tau, 'minutes')
