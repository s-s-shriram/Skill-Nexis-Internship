
"""
Project: Simple ATM Simulator
Description: A menu-driven ATM application with PIN authentication,
             balance inquiry, deposits, and withdrawals.
"""

ATM_PIN = "1234"
INITIAL_BALANCE = 5000.00
MAX_LOGIN_ATTEMPTS = 3


def authenticate_user() -> bool:
    """Authenticate the user using a PIN."""

    print("\n========== ATM LOGIN ==========")

    for attempt in range(1, MAX_LOGIN_ATTEMPTS + 1):
        entered_pin = input("Enter your 4-digit PIN: ").strip()

        if entered_pin == ATM_PIN:
            print("\nLogin successful!")
            return True

        remaining_attempts = MAX_LOGIN_ATTEMPTS - attempt

        if remaining_attempts > 0:
            print(f"Incorrect PIN. {remaining_attempts} attempt(s) remaining.")
        else:
            print("Maximum login attempts exceeded. Account access blocked.")

    return False


def check_balance(balance: float) -> None:
    """Display the current account balance."""

    print("\n========== ACCOUNT BALANCE ==========")
    print(f"Available Balance: Rs. {balance:.2f}")


def deposit_money(balance: float) -> float:
    """Deposit money into the account."""

    print("\n========== CASH DEPOSIT ==========")

    try:
        amount = float(input("Enter deposit amount: Rs. "))

        if amount <= 0:
            print("Error: Deposit amount must be greater than zero.")
            return balance

        balance += amount

        print("Deposit successful!")
        print(f"Deposited Amount: Rs. {amount:.2f}")
        print(f"Updated Balance: Rs. {balance:.2f}")

    except ValueError:
        print("Error: Please enter a valid numeric amount.")

    return balance


def withdraw_money(balance: float) -> float:
    """Withdraw money from the account."""

    print("\n========== CASH WITHDRAWAL ==========")

    try:
        amount = float(input("Enter withdrawal amount: Rs. "))

        if amount <= 0:
            print("Error: Withdrawal amount must be greater than zero.")

        elif amount > balance:
            print("Error: Insufficient account balance.")

        else:
            balance -= amount

            print("Please collect your cash.")
            print(f"Withdrawn Amount: Rs. {amount:.2f}")
            print(f"Remaining Balance: Rs. {balance:.2f}")

    except ValueError:
        print("Error: Please enter a valid numeric amount.")

    return balance


def display_menu() -> None:
    """Display the ATM transaction menu."""

    print("\n========== ATM MENU ==========")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    print("==============================")


def main() -> None:
    """Run the ATM application."""

    balance = INITIAL_BALANCE

    if not authenticate_user():
        return

    while True:
        display_menu()

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            check_balance(balance)

        elif choice == "2":
            balance = deposit_money(balance)

        elif choice == "3":
            balance = withdraw_money(balance)

        elif choice == "4":
            print("\nThank you for using our ATM.")
            print("Please collect your card.")
            break

        else:
            print("Invalid choice. Please select an option from 1 to 4.")


if __name__ == "__main__":
    main()
