
"""
Program 3: CSV Data Analysis using Pandas
Description: Loads student records and performs basic data analysis.
"""

import pandas as pd
from pathlib import Path


def analyze_csv(file_path: Path) -> None:
    """Load and analyze student records."""

    data = pd.read_csv(file_path)

    print("\n========== STUDENT DATA ==========")
    print(data.to_string(index=False))

    print("\n========== DATA ANALYSIS ==========")

    print(f"Total Students: {len(data)}")
    print(f"Average Marks: {data['marks'].mean():.2f}")
    print(f"Highest Marks: {data['marks'].max()}")
    print(f"Lowest Marks: {data['marks'].min()}")

    topper = data.loc[data["marks"].idxmax()]

    print(f"\nTopper Name: {topper['name']}")
    print(f"Topper Marks: {topper['marks']}")

    print("\nDepartment-wise Average Marks:")
    print(data.groupby("department")["marks"].mean())


def main() -> None:
    file_path = Path(__file__).with_name("sample.csv")

    try:
        analyze_csv(file_path)

    except FileNotFoundError:
        print("Error: CSV file not found.")

    except (KeyError, ValueError, pd.errors.ParserError) as error:
        print(f"Data error: {error}")


if __name__ == "__main__":
    main()
