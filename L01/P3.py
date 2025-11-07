investment = float(input('Investment (baht/rai): '))
rice_production = float(input('Rice production (kg/rai): '))
wholesale_price = float(input('Wholesale price (baht/kwian): '))
income = rice_production * wholesale_price / 1000
balance = income - investment

sheet = "Balance = income ({:,.2f}) - investment ({:,.2f}) = {:,.2f} baht/rai"
print(sheet.format(income, investment, balance))