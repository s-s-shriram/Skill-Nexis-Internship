
"""
Assignment 3: Calculator using OOP
Description: Performs arithmetic operations using a Calculator class.
"""


class Calculator:
    """Performs basic arithmetic operations."""

    def add(self, a: float, b: float) -> float:
        return a + b

    def subtract(self, a: float, b: float) -> float:
        return a - b

    def multiply(self, a: float, b: float) -> float:
        return a * b

    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Division by zero is not allowed.")

        return a / b


def main() -> None:
    calculator = Calculator()

    while True:
        print("\n========== CALCULATOR ==========")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "5":
            print("Calculator closed successfully.")
            break

        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice. Please select 1 to 5.")
            continue

        try:
            first_number = float(input("Enter first number: "))
            second_number = float(input("Enter second number: "))

            if choice == "1":
                result = calculator.add(first_number, second_number)

            elif choice == "2":
                result = calculator.subtract(first_number, second_number)

            elif choice == "3":
                result = calculator.multiply(first_number, second_number)

            else:
                result = calculator.divide(first_number, second_number)

            print(f"Result: {result:g}")

        except ValueError:
            print("Error: Please enter valid numeric values.")

        except ZeroDivisionError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
