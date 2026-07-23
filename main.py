from models import PhysicalBook, EBook
from library import Library


def main() -> None:
    """Run a quick demo of the library system."""

    lib = Library("Prabhnoor City Library")

    b1 = PhysicalBook("Harry Potter", "J.K. Rowling", "9780439708180", 5)
    b2 = PhysicalBook("Atomic Habits", "James Clear", "9780735211292", 3)
    b3 = EBook("Clean Code", "Robert Martin", "9780132350884", 2.5)
    b4 = EBook("The Pragmatic Programmer", "David Thomas", "9780135957059", 4.2)

    lib.add_book(b1)
    lib.add_book(b2)
    lib.add_book(b3)
    lib.add_book(b4)

    print(f"Welcome to {Library.get_branch_name()}")
    print(f"Total books: {len(lib)}")
    print()

    print("All books:")
    for book in lib:
        print(" ", book)
    print()

    print("Checking out Harry Potter...")
    lib.checkout_book("9780439708180")
    print(" ", b1)
    print()

    print("Searching for 'atomic':")
    results = lib.find_by_title("atomic")
    for r in results:
        print(" ", r.get_info())
    print()

    print("Library summary:", lib.summary())
    print()

    print("Returning Harry Potter...")
    lib.return_book("9780439708180")
    print(" ", b1)
    print()

    print(f"ISBN valid check: {Library.is_valid_isbn('9780439708180')}")
    print(f"Total books ever created: {b1.total_books}")


if __name__ == "__main__":
    main()
