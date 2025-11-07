def rational_decision(s, p):
    data = s[p]

    if data[0][0] < data[1][0] and data[0][1] < data[1][1]:
        return 0 

    if data[1][0] < data[0][0] and data[1][1] < data[0][1]:
        return 1

    return None

if __name__ == '__main__':
    choices = ['not confess', 'confess']
    s = {'Lobha': [[3, 10], [1, 5]], 'Raga': [[3, 10], [1, 5]]} 
    p = 'Lobha'
    r = rational_decision(s, p)
    print(p, ':', choices[r])

