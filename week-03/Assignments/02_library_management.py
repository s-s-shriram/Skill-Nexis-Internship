
"""
Assignment 2: Library Management System
Description: Manage library books using Object-Oriented Programming.
"""


class Library:
    """Represents a library with book management operations."""

    def __init__(self):
        self.books = {}

    def add_book(self, book_name: str) -> None:
        """Add a new book to the library."""

        book_name = book_name.strip()

        if not book_name:
            print("Book name cannot be empty.")
            return

        if book_name in self.books:
            print("Book already exists.")
            return

        self.books[book_name] = True
        print(f"Book '{book_name}' added successfully.")

    def remove_book(self, book_name: str) -> None:
        """Remove an available book from the library."""

        if book_name not in self.books:
            print("Book not found.")

        elif not self.books[book_name]:
            print("Cannot remove an issued book.")

        else:
            del self.books[book_name]
            print(f"Book '{book_name}' removed successfully.")

    def issue_book(self, book_name: str) -> None:
        """Issue an available book."""

        if book_name not in self.books:
            print("Book not found.")

        elif not self.books[book_name]:
            print("Book is already issued.")

        else:
            self.books[book_name] = False
            print(f"Book '{book_name}' issued successfully.")

    def return_book(self, book_name: str) -> None:
        """Return an issued book."""

        if book_name not in self.books:
            print("Book not found in library records.")

        elif self.books[book_name]:
            print("This book has not been issued.")

        else:
            self.books[book_name] = True
            print(f"Book '{book_name}' returned successfully.")

    def display_books(self) -> None:
        """Display all books and their availability."""

        print("\n========== LIBRARY BOOKS ==========")

        if not self.books:
            print("No books available.")
            return

        for name, available in sorted(self.books.items()):
            status = "Available" if available else "Issued"
            print(f"{name:<30} {status}")


def main() -> None:
    library = Library()

    # Initial sample books
    library.add_book("Python Programming")
    library.add_book("Data Structures")
    library.add_book("Object Oriented Programming")

    while True:
        print("\n========== LIBRARY MENU ==========")
        print("1. Add Book")
        print("2. Remove Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Display Books")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            name = input("Enter book name: ")
            library.add_book(name)

        elif choice == "2":
            name = input("Enter book name to remove: ")
            library.remove_book(name)

        elif choice == "3":
            name = input("Enter book name to issue: ")
            library.issue_book(name)

        elif choice == "4":
            name = input("Enter book name to return: ")
            library.return_book(name)

        elif choice == "5":
            library.display_books()

        elif choice == "6":
            print("Library application closed.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
