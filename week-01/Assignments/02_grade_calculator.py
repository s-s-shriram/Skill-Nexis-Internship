
def calculate_average(marks: list[float]) -> float:
    """Calculate the average of student marks."""
    return sum(marks) / len(marks)


def assign_grade(average: float) -> str:
    """Assign a grade based on the average marks."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    elif average >= 50:
        return "E"
    else:
        return "F"


def main() -> None:
    """Collect marks and display student performance."""
    try:
        subject_count = int(input("Enter number of subjects: "))

        if subject_count <= 0:
            print("Number of subjects must be positive.")
            return

        marks = []

        for i in range(subject_count):
            mark = float(input(f"Enter marks for subject {i + 1}: "))

            if not 0 <= mark <= 100:
                print("Marks must be between 0 and 100.")
                return

            marks.append(mark)

        total = sum(marks)
        average = calculate_average(marks)
        grade = assign_grade(average)

        print("\n===== STUDENT RESULT =====")
        print(f"Total Marks : {total:.2f}")
        print(f"Average     : {average:.2f}")
        print(f"Grade       : {grade}")

    except ValueError:
        print("Invalid input! Please enter valid numeric values.")


if __name__ == "__main__":
    main()
