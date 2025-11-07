"""
Write a function named fire.
The function takes 2 filenames:
one is for covalence bond energies and
another is for the reaction specifying amounts of reactant
and product bonds.
The function reads both files for necessary information,
then calculates activation energy, releasing energy,
and the different energy
and appends the result at the end of the second file
---the reaction-bond file.
"""

def fire(fbond, fcombust):

    # Write your code here!!

    #################################
    ## Get bond-energy information
    #################################

    bond_energy = {}

    with open(fbond, 'r') as f:
        for line in f:
            parts = line.strip().split()  
            bond = parts[0]         
            energy = float(parts[1])    
            bond_energy[bond] = energy

    with open(fcombust, 'r+') as f:
        f.readline()                    # read out the header
        reactant = f.readline()         # read the reactant line (2nd line)
        reactant = reactant.strip().split('+')  # separate each pair of number-symbol

        ###################################################
        # 2. Compute E1
        # E.g., E1 = 4 x energy['C-H'] + 2 x energy['O=O']
        ###################################################

        E1 = 0

        for b in reactant:
            pair = b.strip()            # remove extra space
            num_bonds, bond_symbol = pair.split()
            bond_symbol = bond_symbol.strip()  # clean the whitespace out
            energy = 0 # bond_energy[bond_symbol]
            for key in bond_energy:
                if key == bond_symbol:
                    energy = bond_energy[key]

            E1 += energy * float(num_bonds)

        product = f.readline()
        product = product.strip().split('+') 
        E2 = 0

        for b in product:
            pair = b.strip()            # remove extra space
            num_bonds, bond_symbol = pair.split()
            bond_symbol = bond_symbol.strip()  # clean the whitespace out
            energy = 0 # bond_energy[bond_symbol]
            for key in bond_energy:
                if key == bond_symbol:
                    energy = bond_energy[key]

            E2 += energy * float(num_bonds)

        total_E = E1 - E2
        msg = '\nEa = {:,.1f} kJ, Er = {:,.1f} kJ, E = {:,.1f} kJ'.format(E1, E2, total_E)
        with open(fcombust, 'a') as f:
                f.write(msg)


if __name__ == '__main__':
    fire('bond_energy.txt', 'methane.txt')