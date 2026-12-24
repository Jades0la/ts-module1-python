def main():
    meal_cost = float(input("How much did your meal cost? "))
    percentage = float(input("What percentage would you like to tip? "))

    tip_amount = tip(meal_cost,percentage)
    print(f"Leave ${tip_amount}")

def tip(meal, percentage):
    return meal * percentage

main()
    