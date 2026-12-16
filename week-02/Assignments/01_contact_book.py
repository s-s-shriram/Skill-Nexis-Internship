
"""
Assignment 1: Contact Book
Description: Manage contacts using a Python dictionary.
"""


def add_contact(contacts: dict) -> None:
    """Add a new contact."""

    name = input("Enter contact name: ").strip().title()
    phone = input("Enter phone number: ").strip()

    if not name or not phone:
        print("Name and phone number cannot be empty.")
        return

    if name in contacts:
        print("Contact already exists.")
        return

    if not phone.isdigit() or len(phone) != 10:
        print("Enter a valid 10-digit phone number.")
        return

    contacts[name] = phone
    print(f"Contact '{name}' added successfully.")


def search_contact(contacts: dict) -> None:
    """Search for a contact by name."""

    name = input("Enter name to search: ").strip().title()

    if name in contacts:
        print(f"Name: {name}")
        print(f"Phone: {contacts[name]}")
    else:
        print("Contact not found.")


def update_contact(contacts: dict) -> None:
    """Update an existing contact."""

    name = input("Enter contact name to update: ").strip().title()

    if name not in contacts:
        print("Contact not found.")
        return

    new_phone = input("Enter new phone number: ").strip()

    if not new_phone.isdigit() or len(new_phone) != 10:
        print("Enter a valid 10-digit phone number.")
        return

    contacts[name] = new_phone
    print("Contact updated successfully.")


def delete_contact(contacts: dict) -> None:
    """Delete a contact."""

    name = input("Enter contact name to delete: ").strip().title()

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully.")
    else:
        print("Contact not found.")


def display_contacts(contacts: dict) -> None:
    """Display all saved contacts."""

    print("\n========== CONTACT LIST ==========")

    if not contacts:
        print("No contacts available.")
        return

    for name, phone in sorted(contacts.items()):
        print(f"{name}: {phone}")


def main() -> None:
    contacts = {}

    while True:
        print("\n========== CONTACT BOOK ==========")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. Display All Contacts")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            search_contact(contacts)

        elif choice == "3":
            update_contact(contacts)

        elif choice == "4":
            delete_contact(contacts)

        elif choice == "5":
            display_contacts(contacts)

        elif choice == "6":
            print("Thank you for using Contact Book.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
