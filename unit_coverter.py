# Command-Line Unit Converter

# Length conversion
def km_to_miles(km):
    return km * 0.621371


# Weight conversion
def kg_to_pounds(kg):
    return kg * 2.20462


# Temperature conversion
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# Main program
while True:

    print("\n===== UNIT CONVERTER =====")
    print("1. Kilometers to Miles")
    print("2. Kilograms to Pounds")
    print("3. Celsius to Fahrenheit")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ").strip()

    if choice == "":
        print("Error: Please enter a choice.")
        continue

    if choice == "4":
        print("Thank you for using Unit Converter!")
        break

    if choice not in ["1", "2", "3"]:
        print("Invalid choice! Please select 1, 2, 3 or 4.")
        continue

    try:
        value = input("Enter the value to convert: ").strip()

        if value == "":
            print("Error: Input cannot be empty.")
            continue

        number = float(value)

        if choice == "1":
            result = km_to_miles(number)
            print(f"{number} km = {result:.2f} miles")

        elif choice == "2":
            result = kg_to_pounds(number)
            print(f"{number} kg = {result:.2f} pounds")

        elif choice == "3":
            result = celsius_to_fahrenheit(number)
            print(f"{number} Celsius = {result:.2f} Fahrenheit")

    except ValueError:
        print("Invalid input! Please enter a valid number.")