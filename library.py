from models import Book


class Library:
    """Manages a collection of books."""

    # name of this library branch
    branch_name = "Prabh City Library"

    def __init__(self, name: str) -> None:
        """Set up the library with a name."""
        if not name:
            raise ValueError("library needs a name")
        self._name = name
        # list is best here because order matters when displaying books
        self._books: list[Book] = []
        # dict is best here because we look books up by isbn constantly
        self._catalogue: dict[str, Book] = {}

    def add_book(self, book: Book) -> None:
        """Add a book to the library."""
        if book.isbn in self._catalogue:
            raise ValueError(f"book with isbn {book.isbn} already exists")
        self._books.append(book)
        self._catalogue[book.isbn] = book

    def find_by_isbn(self, isbn: str) -> Book:
        """Find a book by its isbn number."""
        if isbn not in self._catalogue:
            raise KeyError(f"no book found with isbn {isbn}")
        return self._catalogue[isbn]

    def find_by_title(self, title: str) -> list[Book]:
        """Search for books by title, returns a list of matches."""
        matches = [b for b in self._books if title.lower() in b.title.lower()]
        return matches

    def checkout_book(self, isbn: str) -> None:
        """Check out a book by isbn."""
        book = self.find_by_isbn(isbn)
        book.checkout()

    def return_book(self, isbn: str) -> None:
        """Return a book by isbn."""
        book = self.find_by_isbn(isbn)
        book.returned()

    def available_books(self) -> list[Book]:
        """Return a list of all available books."""
        return [b for b in self._books if b.available]

    def summary(self) -> dict[str, int]:
        """Return a summary dict of the library stats."""
        return {
            "total": len(self._books),
            "available": len(self.available_books()),
            "checked_out": len(self._books) - len(self.available_books()),
        }

    @classmethod
    def get_branch_name(cls) -> str:
        """Return the branch name of this library."""
        return cls.branch_name

    @staticmethod
    def is_valid_isbn(isbn: str) -> bool:
        """Check if an isbn is the right length (13 digits)."""
        return isbn.isdigit() and len(isbn) == 13

    def __len__(self) -> int:
        """Return total number of books."""
        return len(self._books)

    def __iter__(self):
        """Allow looping over the library's books."""
        return iter(self._books)

    def __str__(self) -> str:
        """Readable summary of the library."""
        return f"{self._name} - {len(self)} books total"

    def __repr__(self) -> str:
        """Developer string."""
        return f"Library(name='{self._name}')"
