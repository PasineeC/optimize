import math

def cos_sim(a, b):
    sum_ab = 0
    sum_a2 = 0
    sum_b2 = 0 
    for i in range(len(a)):
        sum_ab += a[i] * b[i]
        sum_a2 += a[i] ** 2
        sum_b2 += b[i] ** 2
    
    result = (sum_ab)/((math.sqrt(sum_a2) * math.sqrt(sum_b2)))
    return result

if __name__ == "__main__":
    cs = cos_sim([14, 0, 5], [5, 8, 4])
    print(cs)