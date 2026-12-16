
"""
Program 5: Sorting Using sort() and Lambda
Description: Sorts numbers and words using different sorting keys.
"""


def main() -> None:

    numbers = [45, 12, 89, 3, 27, 10]

    print("Original Numbers:", numbers)

    # Sort numbers in ascending order
    numbers.sort()
    print("Ascending Order:", numbers)

    # Sort numbers in descending order
    numbers.sort(reverse=True)
    print("Descending Order:", numbers)

    # Sort words based on their length
    words = ["Python", "Java", "C", "JavaScript", "SQL"]

    print("\nOriginal Words:", words)

    words.sort(key=lambda word: len(word))

    print("Sorted by Word Length:", words)


if __name__ == "__main__":
    main()
