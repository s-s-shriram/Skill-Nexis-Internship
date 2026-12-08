
def generate_fibonacci(terms: int) -> list[int]:
    """
    Generate Fibonacci sequence up to the specified number of terms.

    Args:
        terms: Number of Fibonacci terms to generate.

    Returns:
        A list containing the Fibonacci sequence.

    Raises:
        ValueError: If the number of terms is negative.
    """
    if terms < 0:
        raise ValueError("Number of terms cannot be negative.")

    sequence = []
    first, second = 0, 1

    for _ in range(terms):
        sequence.append(first)
        first, second = second, first + second

    return sequence


def main() -> None:
    """Get user input and display the Fibonacci sequence."""
    try:
        terms = int(input("Enter the number of terms: "))

        if terms < 0:
            raise ValueError("Number of terms cannot be negative.")

        fibonacci = generate_fibonacci(terms)

        print("Fibonacci sequence:")
        print(*fibonacci, sep=", ")

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
