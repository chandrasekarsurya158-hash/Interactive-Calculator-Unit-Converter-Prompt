"""Interactive calculator and unit converter for Python 3.10+."""


CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "celsius_scale": 9 / 5,
    "celsius_offset": 32,
    "kg_to_pounds": 2.20462,
}


# Read and validate a number entered by the user.
def read_number(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Please enter a valid number.")


# Add two numbers.
def add(a: float, b: float) -> float:
    return a + b


# Subtract the second number from the first.
def subtract(a: float, b: float) -> float:
    return a - b


# Multiply two numbers.
def multiply(a: float, b: float) -> float:
    return a * b


# Divide the first number by the second.
def divide(a: float, b: float) -> float | str:
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Convert kilometers to miles.
def kilometers_to_miles(kilometers: float) -> float:
    return kilometers * CONVERSION_FACTORS["km_to_miles"]


# Convert Celsius to Fahrenheit.
def celsius_to_fahrenheit(celsius: float) -> float:
    return (
        celsius * CONVERSION_FACTORS["celsius_scale"]
        + CONVERSION_FACTORS["celsius_offset"]
    )


# Convert kilograms to pounds.
def kilograms_to_pounds(kilograms: float) -> float:
    return kilograms * CONVERSION_FACTORS["kg_to_pounds"]


# Display the conversion menu and run the selected conversion.
def convert_units() -> None:
    print("\nUnit conversions:")
    print("1) Kilometers to miles")
    print("2) Celsius to Fahrenheit")
    print("3) Kilograms to pounds")
    print("4) Back to main menu")
    choice = input("Choose a conversion (1-4): ").strip()

    if choice == "1":
        value = read_number("Enter kilometers: ")
        print(f"{value} km = {kilometers_to_miles(value)} miles")
    elif choice == "2":
        value = read_number("Enter Celsius: ")
        print(f"{value} C = {celsius_to_fahrenheit(value)} F")
    elif choice == "3":
        value = read_number("Enter kilograms: ")
        print(f"{value} kg = {kilograms_to_pounds(value)} pounds")
    elif choice != "4":
        print("Invalid choice. Please choose an option from 1 to 4.")


# Run the interactive calculator menu.
def main() -> None:
    while True:
        print("\nInteractive Calculator")
        print("1) Add")
        print("2) Subtract")
        print("3) Multiply")
        print("4) Divide")
        print("5) Convert units")
        print("6) Quit")
        choice = input("Choose an option (1-6): ").strip()

        if choice == "6":
            print("Goodbye!")
            break
        if choice in {"1", "2", "3", "4"}:
            first_number = read_number("Enter the first number: ")
            second_number = read_number("Enter the second number: ")

            if choice == "1":
                result = add(first_number, second_number)
            elif choice == "2":
                result = subtract(first_number, second_number)
            elif choice == "3":
                result = multiply(first_number, second_number)
            else:
                result = divide(first_number, second_number)

            print(f"Result: {result}")
        elif choice == "5":
            convert_units()
        else:
            print("Invalid choice. Please choose an option from 1 to 6.")


if __name__ == "__main__":
    main()
