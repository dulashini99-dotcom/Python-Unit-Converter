import converter
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def km_to_miles(km):
    return km * 0.621371


def kg_to_pounds(kg):
    return kg * 2.20462
def show_menu():
    print("\n===== UNIT CONVERTER =====")
    print("1. Celsius to Fahrenheit")
    print("2. Kilometers to Miles")
    print("3. Kilograms to Pounds")
    print("4. Exit")
def main():

    while True:

        show_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "":
            print("Input cannot be blank.")
            continue

        if choice == "4":
            print("Thank you for using Unit Converter!")
            break

        if choice not in ["1", "2", "3"]:
            print("Invalid menu choice.")
            continue

        try:
            value = float(input("Enter the value: "))

        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == "1":
            result = celsius_to_fahrenheit(value)
            print(f"Result: {result:.2f} F")

        elif choice == "2":
            result = km_to_miles(value)
            print(f"Result: {result:.2f} miles")

        elif choice == "3":
            result = kg_to_pounds(value)
            print(f"Result: {result:.2f} pounds")


if __name__ == "__main__":
    main()    