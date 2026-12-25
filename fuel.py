def main():
    while True:
        try:
            fuel_level = input("What is the current fuel level?(as a fraction)").split("/")
            print(percentage(fuel_level[0], fuel_level[1]))
            break
        except (IndexError, ValueError):
            print("Invalid fraction, input a different numerator or denominator.")


def percentage(numerator, denominator):
    try:
        number = round(int(numerator) / int(denominator) * 100)
    except (ValueError, ZeroDivisionError):
        raise ValueError

    if number <= 1:
        return "E"
    elif number < 99:
        return f"{number}%"
    else:
        return "F"


main()

