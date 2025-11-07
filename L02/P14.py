def laplace_smooth(counting, alpha):
    M = len(counting)
    N = sum(counting)
    probabilities = []
    for count in counting:
        p = (count + alpha) / (N + alpha * M)
        probabilities.append(p)
    return probabilities

# counting = [0, 8, 20, 4, 12]
# res = laplace_smooth(counting, 0.1)
# print(res)
