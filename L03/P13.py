def simple_poet(fpoem):
    poet = []
    with open(fpoem, 'r') as f:
        lines = []
        for line in f: 
            lines.append(line.rstrip("\n"))
    return lines

if __name__ == '__main__':
    res = simple_poet('poem.txt')
    print(res)