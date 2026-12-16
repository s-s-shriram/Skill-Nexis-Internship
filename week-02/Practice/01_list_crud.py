
"""
Program 1: List CRUD Operations
Description: Demonstrates Create, Read, Update, and Delete
             operations using a Python list.
"""


def display_items(items: list) -> None:
    """Display all items in the list."""

    if not items:
        print("The list is empty.")
        return

    print("\nCurrent List:")
    for index, item in enumerate(items, start=1):
        print(f"{index}. {item}")


def main() -> None:
    items = []

    while True:
        print("\n========== LIST OPERATIONS ==========")
        print("1. Add Item")
        print("2. View Items")
        print("3. Update Item")
        print("4. Delete Item")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            item = input("Enter item to add: ").strip()

            if item:
                items.append(item)
                print("Item added successfully.")
            else:
                print("Item cannot be empty.")

        elif choice == "2":
            display_items(items)

        elif choice == "3":
            display_items(items)

            try:
                position = int(input("Enter item number to update: "))

                if 1 <= position <= len(items):
                    new_item = input("Enter new item: ").strip()

                    if new_item:
                        items[position - 1] = new_item
                        print("Item updated successfully.")
                    else:
                        print("New item cannot be empty.")
                else:
                    print("Invalid item number.")

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":
            display_items(items)

            try:
                position = int(input("Enter item number to delete: "))

                if 1 <= position <= len(items):
                    removed_item = items.pop(position - 1)
                    print(f"Deleted item: {removed_item}")
                else:
                    print("Invalid item number.")

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "5":
            print("Program closed successfully.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
