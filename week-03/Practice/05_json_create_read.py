
"""
Program 5: JSON File Creation and Reading
Description: Creates a JSON file and reads its stored data.
"""

import json
from pathlib import Path


def create_json_file(file_path: Path) -> None:
    """Create a JSON file with student information."""

    students = [
        {
            "roll_number": 101,
            "name": "Arun",
            "marks": 85
        },
        {
            "roll_number": 102,
            "name": "Bala",
            "marks": 92
        },
        {
            "roll_number": 103,
            "name": "Kumar",
            "marks": 78
        }
    ]

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)

    print("JSON file created successfully.")


def read_json_file(file_path: Path) -> None:
    """Read and display JSON student records."""

    with file_path.open("r", encoding="utf-8") as file:
        students = json.load(file)

    print("\n========== STUDENT JSON DATA ==========")

    for student in students:
        print(f"Roll Number: {student['roll_number']}")
        print(f"Name: {student['name']}")
        print(f"Marks: {student['marks']}")
        print("-" * 30)


def main() -> None:
    file_path = Path(__file__).with_name("students.json")

    try:
        create_json_file(file_path)
        read_json_file(file_path)

    except (OSError, json.JSONDecodeError, KeyError, TypeError) as error:
        print(f"Error processing JSON file: {error}")


if __name__ == "__main__":
    main()
