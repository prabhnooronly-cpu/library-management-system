import pytest
from models import PhysicalBook, EBook
from library import Library


# ── fixtures ──────────────────────────────────────────────────────

@pytest.fixture
def physical_book():
    return PhysicalBook("The Hobbit", "J.R.R. Tolkien", "9780261102217", 3)


@pytest.fixture
def ebook():
    return EBook("Clean Code", "Robert Martin", "9780132350884", 2.5)


@pytest.fixture
def library():
    return Library("Test Library")


# ── Book tests ────────────────────────────────────────────────────

def test_physical_book_str(physical_book):
    assert "The Hobbit" in str(physical_book)
    assert "Tolkien" in str(physical_book)


def test_ebook_str(ebook):
    assert "Clean Code" in str(ebook)
    assert "2.5" in str(ebook)


def test_books_equal_by_isbn(physical_book):
    same = PhysicalBook("The Hobbit", "Tolkien", "9780261102217", 1)
    assert physical_book == same


def test_empty_title_raises():
    with pytest.raises(ValueError):
        PhysicalBook("", "Author", "1234567890123", 1)


def test_negative_stock_raises():
    with pytest.raises(ValueError):
        PhysicalBook("Title", "Author", "1234567890123", -1)


def test_negative_filesize_raises():
    with pytest.raises(ValueError):
        EBook("Title", "Author", "1234567890123", -5.0)


# ── checkout / return tests ───────────────────────────────────────

def test_checkout_makes_unavailable(physical_book):
    physical_book.checkout()
    assert not physical_book.available


def test_return_makes_available(physical_book):
    physical_book.checkout()
    physical_book.returned()
    assert physical_book.available


def test_double_checkout_raises(physical_book):
    physical_book.checkout()
    with pytest.raises(RuntimeError):
        physical_book.checkout()


def test_return_without_checkout_raises(physical_book):
    with pytest.raises(RuntimeError):
        physical_book.returned()


# ── Library tests ─────────────────────────────────────────────────

def test_add_book(library, physical_book):
    library.add_book(physical_book)
    assert len(library) == 1


def test_find_by_isbn(library, physical_book):
    library.add_book(physical_book)
    found = library.find_by_isbn("9780261102217")
    assert found == physical_book


def test_find_by_title(library, physical_book):
    library.add_book(physical_book)
    results = library.find_by_title("hobbit")
    assert len(results) == 1


def test_duplicate_isbn_raises(library, physical_book):
    library.add_book(physical_book)
    duplicate = PhysicalBook("Other", "Author", "9780261102217", 1)
    with pytest.raises(ValueError):
        library.add_book(duplicate)


def test_summary(library, physical_book, ebook):
    library.add_book(physical_book)
    library.add_book(ebook)
    physical_book.checkout()
    s = library.summary()
    assert s["total"] == 2
    assert s["available"] == 1
    assert s["checked_out"] == 1


def test_is_valid_isbn():
    assert Library.is_valid_isbn("9780261102217") is True
    assert Library.is_valid_isbn("123") is False


def test_library_iterable(library, physical_book, ebook):
    library.add_book(physical_book)
    library.add_book(ebook)
    titles = [b.title for b in library]
    assert "The Hobbit" in titles
    assert "Clean Code" in titles
