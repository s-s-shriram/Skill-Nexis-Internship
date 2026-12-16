
"""
Assignment 2: Word Counter
Description: Counts words, lines, and characters from a text file.
"""

from pathlib import Path


def count_file_content(file_path: str) -> None:
    """Count words, lines, and characters in a text file."""

    path = Path(file_path)

    try:
        with path.open("r", encoding="utf-8") as file:
            content = file.read()

        words = content.split()
        lines = content.splitlines()
        characters = len(content)

        print("\n========== FILE STATISTICS ==========")
        print(f"File Name: {path.name}")
        print(f"Total Words: {len(words)}")
        print(f"Total Lines: {len(lines)}")
        print(f"Total Characters: {characters}")

    except FileNotFoundError:
        print("Error: File not found. Check the file path.")

    except PermissionError:
        print("Error: Permission denied while reading the file.")

    except OSError as error:
        print(f"File error: {error}")


def main() -> None:
    file_path = input("Enter text file path: ").strip()

    if not file_path:
        print("File path cannot be empty.")
        return

    count_file_content(file_path)


if __name__ == "__main__":
    main()
