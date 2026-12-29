
"""
Program 4: Line Graph using Matplotlib
Description: Visualizes weekly sales using a line chart.
"""

import matplotlib.pyplot as plt


def plot_weekly_sales() -> None:
    """Create and display a weekly sales line graph."""

    weeks = ["Week 1", "Week 2", "Week 3", "Week 4", "Week 5"]
    sales = [120, 150, 135, 180, 210]

    plt.figure(figsize=(9, 5))

    plt.plot(
        weeks,
        sales,
        marker="o",
        linestyle="-",
        linewidth=2,
        label="Weekly Sales"
    )

    plt.title("Weekly Sales Analysis")
    plt.xlabel("Weeks")
    plt.ylabel("Sales (Units)")

    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    plt.savefig("weekly_sales.png")
    plt.show()


def main() -> None:
    plot_weekly_sales()


if __name__ == "__main__":
    main()
