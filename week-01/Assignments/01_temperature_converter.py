
def celsius_to_fahrenheit(celsius: float) -> float:
    """
    Convert Celsius to Fahrenheit.

    Args:
        celsius: Temperature in Celsius.

    Returns:
        Temperature in Fahrenheit.
    """
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """
    Convert Fahrenheit to Celsius.

    Args:
        fahrenheit: Temperature in Fahrenheit.

    Returns:
        Temperature in Celsius.
    """
    return (fahrenheit - 32) * 5 / 9


def main() -> None:
    """Display menu and perform temperature conversion."""
    print("\n===== TEMPERATURE CONVERTER =====")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    try:
        choice = int(input("Enter your choice (1 or 2): "))

        if choice not in (1, 2):
            print("Invalid choice! Please select 1 or 2.")
            return

        temperature = float(input("Enter temperature: "))

        if choice == 1:
            result = celsius_to_fahrenheit(temperature)
            print(f"{temperature:.2f}°C = {result:.2f}°F")

        else:
            result = fahrenheit_to_celsius(temperature)
            print(f"{temperature:.2f}°F = {result:.2f}°C")

    except ValueError:
        print("Invalid input! Please enter a valid number.")


if __name__ == "__main__":
    main()
