
"""
Assignment 3: JSON File Reader
Description: Reads JSON data and displays it in formatted output.
"""

import json
from pathlib import Path


def read_json_file(file_path: str) -> None:
    """Load and display JSON data."""

    path = Path(file_path)

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        print("\n========== JSON DATA ==========")

        print(json.dumps(data, indent=4, ensure_ascii=False))

        if isinstance(data, dict) and "students" in data:
            print("\n========== STUDENT DETAILS ==========")

            for student in data["students"]:
                print(f"Roll Number: {student['roll_number']}")
                print(f"Name: {student['name']}")
                print(f"Marks: {student['marks']}")
                print("-" * 30)

    except FileNotFoundError:
        print("Error: JSON file not found.")

    except json.JSONDecodeError as error:
        print(f"Invalid JSON format: {error}")

    except PermissionError:
        print("Error: Permission denied.")

    except OSError as error:
        print(f"File error: {error}")

    except (KeyError, TypeError) as error:
        print(f"Invalid student data structure: {error}")


def main() -> None:
    file_path = input("Enter JSON file path: ").strip()

    if not file_path:
        print("File path cannot be empty.")
        return

    read_json_file(file_path)


if __name__ == "__main__":
    main()
