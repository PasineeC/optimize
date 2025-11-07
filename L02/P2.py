def ch4combus(CH4, O2):
    H = 1.008
    C = 12.011
    O = 15.999

    M_CH4 = C + (4 * H)
    M_O2 = 2 * O
    M_CO2 = C + (2 * O)
    M_H2O = (2 * H) + O

    mol_ch4 = CH4 / M_CH4
    mol_o2 = O2 / M_O2

    if mol_ch4 > mol_o2 / 2:  # O2 limiting
        mol_reacted = mol_o2 / 2
        mol_ch4_left = mol_ch4 - mol_reacted
        mol_o2_left = 0
    else:  # CH4 limiting
        mol_reacted = mol_ch4
        mol_ch4_left = 0
        mol_o2_left = mol_o2 - 2 * mol_ch4

    # Products
    mol_co2 = mol_reacted
    mol_h2o = 2 * mol_reacted

    # Convert to grams
    g_ch4_left = mol_ch4_left * M_CH4
    g_o2_left = mol_o2_left * M_O2
    g_co2 = mol_co2 * M_CO2
    g_h2o = mol_h2o * M_H2O

    return g_ch4_left, g_o2_left, g_co2, g_h2o

if __name__ == '__main__':
    m = input('Methane (CH4, in g):')
    o = input('Oxygen (O2, in g):')
    print('CH4: %.2f g. O2 %.2f g. CO2 %.2f g. H2O %.2f g'%
        ch4combus(float(m), float(o)))

