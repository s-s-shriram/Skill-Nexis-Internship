
"""
Program 2: Text File Merger
Description: Combines the contents of two text files into one file.
"""

from pathlib import Path


def merge_files(file1: Path, file2: Path, output_file: Path) -> None:
    """Merge two text files into a third file."""

    with file1.open("r", encoding="utf-8") as first:
        content1 = first.read()

    with file2.open("r", encoding="utf-8") as second:
        content2 = second.read()

    with output_file.open("w", encoding="utf-8") as output:
        output.write(content1)

        if content1 and not content1.endswith("\n"):
            output.write("\n")

        output.write(content2)

    print("Files merged successfully!")
    print(f"Output File: {output_file.name}")


def main() -> None:
    folder = Path(__file__).parent

    file1 = folder / "01_file1.txt"
    file2 = folder / "02_file2.txt"
    output_file = folder / "merged_output.txt"

    try:
        merge_files(file1, file2, output_file)

    except FileNotFoundError as error:
        print(f"Error: Required file not found: {error.filename}")

    except OSError as error:
        print(f"File error: {error}")


if __name__ == "__main__":
    main()
