# Currency.py -codedex
# This program asks the user how much money they have in
# pesos, soles, and reais, and converts the total into USD

# Exchange rate as of the moment i made this
# 1 unit of currency to USD
peso_rate = 0.00027
soles_rate = 0.29
reais_rate = 0.20

# Ask the user for the amount of each currency they have
peso_amount = float(input("How many pesos do you have bro? "))
soles_amount = float(input("How many soles do you have twin? "))
reais_amount = float(input("How many reais do you have son? "))

# Converts each currency into USD
peso_to_usd = peso_amount * peso_rate
soles_to_usd = soles_amount * soles_rate
reais_to_usd = reais_amount * reais_rate

# Add up all the converted currency together
total_usd = peso_to_usd + soles_to_usd + reais_to_usd

# Displays the final total in USD
print("Your total in USD is:", total_usd)