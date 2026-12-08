
from math import isqrt


def check_even_or_odd(number: int) -> str:
    """Determine whether a number is even or odd."""
    return "Even" if number % 2 == 0 else "Odd"


def check_prime(number: int) -> bool:
    """
    Check whether a number is prime.

    Args:
        number: Integer to be checked.

    Returns:
        True if prime, otherwise False.
    """
    if number < 2:
        return False

    for divisor in range(2, isqrt(number) + 1):
        if number % divisor == 0:
            return False

    return True


def main() -> None:
    """Get a number and display its properties."""
    try:
        number = int(input("Enter an integer: "))

        even_odd = check_even_or_odd(number)
        prime_status = check_prime(number)

        print("\n===== NUMBER ANALYSIS =====")
        print(f"Number       : {number}")
        print(f"Even or Odd  : {even_odd}")
        print(f"Prime Status : {'Prime' if prime_status else 'Not Prime'}")

    except ValueError:
        print("Invalid input! Please enter an integer.")


if __name__ == "__main__":
    main()
