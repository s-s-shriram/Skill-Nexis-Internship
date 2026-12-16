
"""
Program 4: Largest and Smallest Number
Description: Finds the maximum and minimum values in a list.
"""


def find_largest_smallest(numbers: list) -> tuple:
    """Return the largest and smallest numbers."""

    largest = max(numbers)
    smallest = min(numbers)

    return largest, smallest


def main() -> None:
    try:
        values = input(
            "Enter numbers separated by spaces: "
        ).split()

        numbers = [float(value) for value in values]

        if not numbers:
            print("Please enter at least one number.")
            return

        largest, smallest = find_largest_smallest(numbers)

        print("\n========== RESULT ==========")
        print(f"Numbers: {numbers}")
        print(f"Largest Number: {largest:g}")
        print(f"Smallest Number: {smallest:g}")

    except ValueError:
        print("Invalid input. Please enter only numbers.")


if __name__ == "__main__":
    main()
