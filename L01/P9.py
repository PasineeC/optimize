def find_triad(note1):
    
    note2 = (note1 + 1) % 7 + 1
    note3 = (note2 + 1) % 7 + 1
    
    return note2, note3



if __name__ == '__main__':
    n1 = int(input('The first note:'))

    n2, n3 = find_triad(n1)

    scale = 'CDEFGAB'
    print('Triad: ', str(n1), str(n2), str(n3))
    print(scale[n1-1]+','+scale[n2-1]+','+scale[n3-1])
