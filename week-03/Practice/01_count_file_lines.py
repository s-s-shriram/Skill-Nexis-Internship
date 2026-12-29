
"""
Program 1: File Line Counter
Description: Reads a text file and counts its total lines.
"""

from pathlib import Path


def count_lines(file_path: Path) -> int:
    """Return the number of lines in a text file."""

    with file_path.open("r", encoding="utf-8") as file:
        return sum(1 for line in file)


def main() -> None:
    file_path = Path(__file__).with_name("sample.txt")

    try:
        total_lines = count_lines(file_path)

        print("\n========== FILE LINE COUNTER ==========")
        print(f"File Name: {file_path.name}")
        print(f"Total Lines: {total_lines}")

    except FileNotFoundError:
        print("Error: File not found.")

    except OSError as error:
        print(f"File error: {error}")


if __name__ == "__main__":
    main()
