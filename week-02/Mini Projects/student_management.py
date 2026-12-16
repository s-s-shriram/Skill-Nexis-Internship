
"""
Project: Student Management System
Description: Manage student records using Python and CSV file storage.

Features:
    1. Add student
    2. View all students
    3. Search student by roll number
    4. Delete student
    5. Exit

Storage: students.csv
"""

import csv
from pathlib import Path


# CSV file location: same folder as this Python program
FILE_PATH = Path(__file__).with_name("students.csv")

FIELD_NAMES = ["roll_number", "name", "marks"]


def load_students() -> list:
    """Load student records from the CSV file."""

    if not FILE_PATH.exists():
        return []

    try:
        with FILE_PATH.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != FIELD_NAMES:
                print("Warning: CSV file has an invalid format.")
                return []

            students = []

            for row in reader:
                students.append({
                    "roll_number": row["roll_number"],
                    "name": row["name"],
                    "marks": row["marks"]
                })

            return students

    except (OSError, csv.Error) as error:
        print(f"Error loading student records: {error}")
        return []


def save_students(students: list) -> bool:
    """Save all student records to the CSV file."""

    try:
        with FILE_PATH.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)

            writer.writeheader()
            writer.writerows(students)

        return True

    except (OSError, csv.Error) as error:
        print(f"Error saving student records: {error}")
        return False


def add_student(students: list) -> None:
    """Add a new student record."""

    print("\n========== ADD STUDENT ==========")

    roll_number = input("Enter roll number: ").strip()

    if not roll_number:
        print("Roll number cannot be empty.")
        return

    if any(student["roll_number"] == roll_number for student in students):
        print("A student with this roll number already exists.")
        return

    name = input("Enter student name: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return

    try:
        marks = float(input("Enter student marks (0-100): "))

        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return

    except ValueError:
        print("Invalid marks. Please enter a numeric value.")
        return

    student = {
        "roll_number": roll_number,
        "name": name,
        "marks": f"{marks:g}"
    }

    students.append(student)

    if save_students(students):
        print("\nStudent added successfully!")
    else:
        students.pop()
        print("Student could not be saved.")


def view_students(students: list) -> None:
    """Display all student records."""

    print("\n========== STUDENT RECORDS ==========")

    if not students:
        print("No student records found.")
        return

    print(f"{'Roll Number':<15}{'Name':<25}{'Marks':>10}")
    print("-" * 50)

    for student in students:
        print(
            f"{student['roll_number']:<15}"
            f"{student['name']:<25}"
            f"{student['marks']:>10}"
        )

    print("-" * 50)
    print(f"Total Students: {len(students)}")


def search_student(students: list) -> None:
    """Search for a student using their roll number."""

    print("\n========== SEARCH STUDENT ==========")

    roll_number = input("Enter roll number to search: ").strip()

    for student in students:
        if student["roll_number"] == roll_number:
            print("\nStudent found!")
            print(f"Roll Number: {student['roll_number']}")
            print(f"Name: {student['name']}")
            print(f"Marks: {student['marks']}")
            return

    print("Student record not found.")


def delete_student(students: list) -> None:
    """Delete a student record using their roll number."""

    print("\n========== DELETE STUDENT ==========")

    roll_number = input("Enter roll number to delete: ").strip()

    for index, student in enumerate(students):
        if student["roll_number"] == roll_number:
            print(f"Student Name: {student['name']}")

            confirmation = input(
                "Are you sure you want to delete this record? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":
                deleted_student = students.pop(index)

                if save_students(students):
                    print(
                        f"Student {deleted_student['name']} "
                        "deleted successfully."
                    )
                else:
                    students.insert(index, deleted_student)
                    print("Could not save the deletion.")

            else:
                print("Deletion cancelled.")

            return

    print("Student record not found.")


def display_menu() -> None:
    """Display the application menu."""

    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")
    print("=" * 49)


def main() -> None:
    """Run the Student Management System."""

    students = load_students()

    print("\nWelcome to Student Management System!")
    print(f"Loaded {len(students)} student record(s).")

    while True:
        display_menu()

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            delete_student(students)

        elif choice == "5":
            print("\nThank you for using Student Management System.")
            print("All saved records are stored in the CSV file.")
            break

        else:
            print("Invalid choice. Please select between 1 and 5.")


if __name__ == "__main__":
    main()
