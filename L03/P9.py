"""
Write a function named sweet to take 2 filenames:
one is for a sweetness table and
another one is for sweeteners in a drink.
The function calculates estimated sweetness of the drink
comparable to 10% sucrose solution,
and appends its calculate to the end of the second file
---the drink-sweetener file.
"""

def sweet(fsweet, fdrink):

    # Retrieve sweetness dict
    sweetness = {}
    with open(fsweet, 'r') as f:
        next(f) 
        for line in f:
            parts = line.strip().split()  
            if len(parts) >= 2:
                substance = parts[0]         
                level = float(parts[1])    
                sweetness[substance] = level

    sweet_sum = 0
    with open(fdrink, 'r') as f:
        for line in f:
            parts = line.strip().split()
            for key in sweetness:
                if key == parts[0]:
                    sweet_sum += sweetness[key] * float(parts[1])



    # write/append message to the end of file
    msg = "\nSweet as {:.1f}% sucrose solution".format(sweet_sum)
    with open(fdrink, 'a') as f:
        f.write(msg)

if __name__ == '__main__':
    test = sweet('sweetness1.txt', 'CocaPanda.txt')