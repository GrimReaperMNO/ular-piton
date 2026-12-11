eat = int(input("How many times a week do you eat at the student cafeteria? "))
price = float(input("The price of a typical student lunch? "))
money = float(input("How much money do you spend on groceries in a week? "))
weekly = eat * price + money
daily = weekly / 7
print()
print("Average food expenditure:")
print("Daily: " + str(daily) + " euros" )
print("Weekly: " + str(weekly) + " euros")

