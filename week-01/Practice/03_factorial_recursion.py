
def factorial(number: int) -> int:
    """
    Calculate the factorial of a non-negative integer
    using recursion.

    Args:
        number: A non-negative integer.

    Returns:
        The factorial of the given number.

    Raises:
        ValueError: If the number is negative.
    """
    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    # Base case
    if number == 0 or number == 1:
        return 1

    # Recursive case
    return number * factorial(number - 1)


def main() -> None:
    """Get input and display the factorial result."""
    try:
        number = int(input("Enter a non-negative integer: "))

        result = factorial(number)

        print(f"Factorial of {number} is {result}")

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
