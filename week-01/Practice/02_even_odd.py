
def check_even_or_odd(number: int) -> str:
    """
    Check whether a given integer is even or odd.

    Args:
        number: Integer value entered by the user.

    Returns:
        'Even' if the number is even, otherwise 'Odd'.
    """
    return "Even" if number % 2 == 0 else "Odd"


def main() -> None:
    """Get user input and display the result."""
    try:
        number = int(input("Enter an integer: "))
        result = check_even_or_odd(number)

        print(f"{number} is an {result.lower()} number.")

    except ValueError:
        print("Invalid input! Please enter a valid integer.")


if __name__ == "__main__":
    main()
