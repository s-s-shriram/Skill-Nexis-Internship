
"""
Project: Billing System
Description: OOP-based billing application using Product and Bill classes.

Features:
    1. Add products
    2. Calculate subtotal
    3. Calculate tax
    4. Calculate final bill
    5. Display formatted receipt
"""


class Product:
    """Represents an individual product."""

    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_total(self) -> float:
        """Calculate total price for this product."""

        return self.price * self.quantity


class Bill:
    """Manages products and calculates the final bill."""

    TAX_RATE = 0.05  # 5% tax

    def __init__(self):
        self.products = []

    def add_product(self, product: Product) -> None:
        """Add a product to the bill."""

        self.products.append(product)
        print(f"Product '{product.name}' added successfully.")

    def calculate_subtotal(self) -> float:
        """Calculate total amount before tax."""

        return sum(
            product.calculate_total()
            for product in self.products
        )

    def calculate_tax(self) -> float:
        """Calculate tax amount."""

        return self.calculate_subtotal() * self.TAX_RATE

    def calculate_final_total(self) -> float:
        """Calculate final amount including tax."""

        return self.calculate_subtotal() + self.calculate_tax()

    def display_bill(self) -> None:
        """Display the final bill in tabular format."""

        if not self.products:
            print("\nNo products added to the bill.")
            return

        print("\n" + "=" * 72)
        print(" " * 25 + "CUSTOMER BILL")
        print("=" * 72)

        print(
            f"{'Product':<20}"
            f"{'Price':>12}"
            f"{'Quantity':>12}"
            f"{'Total':>15}"
        )

        print("-" * 72)

        for product in self.products:
            print(
                f"{product.name:<20}"
                f"{product.price:>12.2f}"
                f"{product.quantity:>12}"
                f"{product.calculate_total():>15.2f}"
            )

        print("-" * 72)

        subtotal = self.calculate_subtotal()
        tax = self.calculate_tax()
        final_total = self.calculate_final_total()

        print(f"{'Subtotal:':>44} Rs. {subtotal:>12.2f}")
        print(
            f"{'Tax (5%):':>44} Rs. {tax:>12.2f}"
        )

        print("=" * 72)
        print(f"{'FINAL AMOUNT:':>44} Rs. {final_total:>12.2f}")
        print("=" * 72)

        print("\nThank you for shopping with us!")


def main() -> None:
    """Run the billing application."""

    bill = Bill()

    print("\n========== BILLING SYSTEM ==========")

    while True:
        print("\n1. Add Product")
        print("2. Generate Bill")
        print("3. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            print("\n========== ADD PRODUCT ==========")

            name = input("Enter product name: ").strip()

            if not name:
                print("Product name cannot be empty.")
                continue

            try:
                price = float(input("Enter product price: Rs. "))
                quantity = int(input("Enter product quantity: "))

                if price <= 0:
                    print("Price must be greater than zero.")
                    continue

                if quantity <= 0:
                    print("Quantity must be greater than zero.")
                    continue

                product = Product(name, price, quantity)
                bill.add_product(product)

            except ValueError:
                print("Invalid input. Enter valid price and quantity.")

        elif choice == "2":
            bill.display_bill()

        elif choice == "3":
            print("\nThank you for using the Billing System.")
            break

        else:
            print("Invalid choice. Please select 1, 2 or 3.")


if __name__ == "__main__":
    main()
