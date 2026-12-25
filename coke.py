def main():
    valid_options = [25, 10, 5]
    amount_due = 50
    amount_paid = 0

    while amount_due > 0:
        choice = int(input("Choose an option between (25, 10, 5): "))

        if choice in valid_options:
            amount_paid += choice
            amount_due = 50 - amount_paid

            if amount_due > 0:
                print(f"Amount due: {amount_due}")
            else:
                print(f"Change owed: {-amount_due}")
        else:
            print("Invalid choice please choose again.")


main()


