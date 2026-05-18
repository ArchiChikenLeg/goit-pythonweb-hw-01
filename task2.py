from abc import ABC, abstractmethod
from typing import List
import logging

logging.basicConfig(level=logging.INFO)


# --- SRP ---
class Book:
    def __init__(self, title: str, author: str, year: str) -> None:
        self.title = title
        self.author = author
        self.year = year


# --- ISP ---
class LibraryInterface(ABC):
    @abstractmethod
    def add_book(self, book: Book) -> None:
        pass

    @abstractmethod
    def remove_book(self, title: str) -> None:
        pass

    @abstractmethod
    def get_books(self) -> List[Book]:
        pass


# --- Реалізація ---
class Library(LibraryInterface):
    def __init__(self) -> None:
        self._books: List[Book] = []

    def add_book(self, book: Book) -> None:
        self._books.append(book)

    def remove_book(self, title: str) -> None:
        self._books = [b for b in self._books if b.title != title]

    def get_books(self) -> List[Book]:
        return self._books


# --- DIP ---
class LibraryManager:
    def __init__(self, library: LibraryInterface) -> None:
        self.library = library

    def add_book(self, title: str, author: str, year: str) -> None:
        book = Book(title, author, year)
        self.library.add_book(book)
        logging.info(f"Book added: {title}")

    def remove_book(self, title: str) -> None:
        self.library.remove_book(title)
        logging.info(f"Book removed: {title}")

    def show_books(self) -> None:
        books = self.library.get_books()
        for book in books:
            logging.info(f"Title: {book.title}, Author: {book.author}, Year: {book.year}")


# --- CLI ---
def main() -> None:
    library: LibraryInterface = Library()
    manager = LibraryManager(library)

    while True:
        command = input("Enter command (add, remove, show, exit): ").strip().lower()

        match command:
            case "add":
                title = input("Enter book title: ").strip()
                author = input("Enter book author: ").strip()
                year = input("Enter book year: ").strip()
                manager.add_book(title, author, year)

            case "remove":
                title = input("Enter book title to remove: ").strip()
                manager.remove_book(title)

            case "show":
                manager.show_books()

            case "exit":
                break

            case _:
                logging.info("Invalid command. Please try again.")


if __name__ == "__main__":
    main()