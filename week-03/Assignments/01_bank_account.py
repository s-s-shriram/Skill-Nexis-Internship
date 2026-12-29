
"""
Assignment 1: Bank Account Management
Description: Demonstrates OOP using a BankAccount class.
"""


class BankAccount:
    """Represents a simple bank account."""

    def __init__(self, account_holder: str, balance: float = 0.0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount: float) -> None:
        """Deposit money into the account."""

        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return

        self.balance += amount
        print(f"Rs. {amount:.2f} deposited successfully.")

    def withdraw(self, amount: float) -> None:
        """Withdraw money from the account."""

        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")

        elif amount > self.balance:
            print("Insufficient account balance.")

        else:
            self.balance -= amount
            print(f"Rs. {amount:.2f} withdrawn successfully.")

    def display_balance(self) -> None:
        """Display account information."""

        print("\n========== ACCOUNT DETAILS ==========")
        print(f"Account Holder: {self.account_holder}")
        print(f"Available Balance: Rs. {self.balance:.2f}")


def main() -> None:
    account = BankAccount("Arun", 5000.00)

    while True:
        print("\n========== BANK ACCOUNT MENU ==========")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Display Balance")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            try:
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)
            except ValueError:
                print("Please enter a valid amount.")

        elif choice == "2":
            try:
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)
            except ValueError:
                print("Please enter a valid amount.")

        elif choice == "3":
            account.display_balance()

        elif choice == "4":
            print("Thank you for using our banking application.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
