import pytest
from library_system import Book, Library

# --- Book Tests ---
def test_book_borrow_success():
    book = Book("Clean Code", "Robert Cecil Martin")
    success = book.borrow()
    assert success is True
    assert book.available is False

# --- Library Tests ---
def test_library_initialization():
    lib = Library()
    assert len(lib.books) == 0

def test_add_book():
    lib = Library()
    lib.add_book("The Hobbit", "Tolkien")
    assert len(lib.books) == 1
    assert lib.books[0].title == "The Hobbit"
    assert lib.books[0].available is True

def test_check_availability_exists():
    lib = Library()
    lib.add_book("Dune", "Frank Herbert")
    assert lib.is_available("Dune") is True

def test_check_availability_not_exists():
    lib = Library()
    assert lib.is_available("Unknown") is False

def test_borrow_book_available():
    lib = Library()
    lib.add_book("Dune", "Frank Herbert")
    result = lib.borrow_book("Dune")
    assert result is True
    assert lib.books[0].available is False

def test_borrow_book_already_borrowed():
    lib = Library()
    lib.add_book("Dune", "Frank Herbert")
    lib.borrow_book("Dune")
    result = lib.borrow_book("Dune")
    assert result is False

def test_borrow_book_not_in_library():
    lib = Library()
    result = lib.borrow_book("1984")
    assert result is False

def test_return_book_valid():
    lib = Library()
    lib.add_book("Dune", "Frank Herbert")
    lib.borrow_book("Dune")
    result = lib.return_book("Dune")
    assert result is True
    assert lib.books[0].available is True

def test_return_book_not_exists():
    lib = Library()
    assert lib.return_book("Fake Book") is False

def test_return_book_already_available():
    lib = Library()
    lib.add_book("Dune", "Frank Herbert")
    result = lib.return_book("Dune")
    assert result is True # Still returns True as per logic