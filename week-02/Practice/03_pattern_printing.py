
"""
Program 3: Star Pattern Printing
Description: Prints a right-angled triangle using nested loops.
"""


def print_star_pattern(rows: int) -> None:
    """Print a right-angled triangle star pattern."""

    for i in range(1, rows + 1):
        for j in range(i):
            print("*", end=" ")

        print()


def main() -> None:
    try:
        rows = int(input("Enter the number of rows: "))

        if rows <= 0:
            print("Please enter a positive number.")
            return

        print("\n========== STAR PATTERN ==========")
        print_star_pattern(rows)

    except ValueError:
        print("Please enter a valid integer.")


if __name__ == "__main__":
    main()
