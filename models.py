from abc import ABC, abstractmethod


class Book(ABC):
    """Base class for all books in the library."""

    # every book we add gets counted here
    total_books = 0

    def __init__(self, title: str, author: str, isbn: str) -> None:
        """Set up a book with title, author and isbn."""
        if not title or not author or not isbn:
            raise ValueError("title, author and isbn cant be empty")
        self._title = title
        self._author = author
        self._isbn = isbn
        self._available = True
        Book.total_books += 1

    @abstractmethod
    def get_info(self) -> str:
        """Each book type returns its own info string."""

    @property
    def title(self) -> str:
        """Return the book title."""
        return self._title

    @property
    def author(self) -> str:
        """Return the book author."""
        return self._author

    @property
    def isbn(self) -> str:
        """Return the isbn."""
        return self._isbn

    @property
    def available(self) -> bool:
        """Return whether the book is available."""
        return self._available

    def checkout(self) -> None:
        """Mark the book as checked out."""
        if not self._available:
            raise RuntimeError(f"'{self._title}' is already checked out")
        self._available = False

    def returned(self) -> None:
        """Mark the book as returned."""
        if self._available:
            raise RuntimeError(f"'{self._title}' was not checked out")
        self._available = True

    def __str__(self) -> str:
        """Readable version for users."""
        status = "available" if self._available else "checked out"
        return f"{self._title} by {self._author} (ISBN: {self._isbn}) - {status}"

    def __repr__(self) -> str:
        """Developer version showing how to recreate the object."""
        return f"Book(title='{self._title}', author='{self._author}', isbn='{self._isbn}')"

    def __eq__(self, other: object) -> bool:
        """Two books are the same if they have the same isbn."""
        if not isinstance(other, Book):
            return NotImplemented
        return self._isbn == other._isbn


class PhysicalBook(Book):
    """A physical paper book that has a stock count."""

    def __init__(self, title: str, author: str, isbn: str, stock: int) -> None:
        """Set up a physical book with a stock number."""
        super().__init__(title, author, isbn)
        if stock < 0:
            raise ValueError("stock cannot be negative")
        self._stock = stock

    @property
    def stock(self) -> int:
        """Return current stock."""
        return self._stock

    def get_info(self) -> str:
        """Return info specific to physical books."""
        return f"{self._title} - physical copy, {self._stock} copies in stock"

    def __str__(self) -> str:
        """Add stock info on top of the base string."""
        return f"{super().__str__()} [{self._stock} copies]"


class EBook(Book):
    """A digital book with a file size."""

    def __init__(self, title: str, author: str, isbn: str, file_size_mb: float) -> None:
        """Set up an ebook with its file size."""
        super().__init__(title, author, isbn)
        if file_size_mb <= 0:
            raise ValueError("file size has to be more than 0")
        self._file_size_mb = file_size_mb

    @property
    def file_size_mb(self) -> float:
        """Return the file size in MB."""
        return self._file_size_mb

    def get_info(self) -> str:
        """Return info specific to ebooks."""
        return f"{self._title} - eBook, {self._file_size_mb} MB"

    def __str__(self) -> str:
        """Add file size info on top of the base string."""
        return f"{super().__str__()} [eBook {self._file_size_mb}MB]"
