from abc import ABC, abstractmethod
import logging


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


class Book:
    def __init__(self, title: str, author: str, year: int) -> None:
        self.title = title
        self.author = author
        self.year = year


class LibraryInterface(ABC):
    @abstractmethod
    def add_book(self, title: str, author: str, year: int): ...

    @abstractmethod
    def remove_book(self, title: str): ...

    @abstractmethod
    def show_books(self): ...


class Library(LibraryInterface):
    def __init__(self):
        self.books = []

    def add_book(self, title: str, author: str, year: int) -> None:
        book = Book(title, author, year)
        self.books.append(book)
        logging.info(f"Added book: {title} by {author} ({year})")

    def remove_book(self, title: str):
        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                logging.info(f"Removed book: {title}")
                break

    def show_books(self) -> None:
        for book in self.books:
            logging.info(f"{book.title} by {book.author} ({book.year})")


class LibraryManager:
    def __init__(self, library: LibraryInterface):
        self.library = library

    def add_book(self, title: str, author: str, year: int) -> None:
        self.library.add_book(title, author, year)

    def remove_book(self, title: str) -> None:
        self.library.remove_book(title)

    def show_books(self) -> None:
        self.library.show_books()


def main():
    library = Library()
    manager = LibraryManager(library)

    while True:
        command = input("Enter command (add, remove, show, exit): ").strip().lower()

        match command:
            case "add":
                title = input("Enter book title: ").strip()
                author = input("Enter book author: ").strip()

                try:
                    year = int(input("Enter publication year: ").strip())
                except ValueError:
                    logging.warning("Invalid year. Please enter a number.")
                    continue
                manager.add_book(title, author, year)
            case "remove":
                title = input("Enter book title to remove: ").strip()
                manager.remove_book(title)
            case "show":
                manager.show_books()
            case "exit":
                break
            case _:
                logging.warning("Unknown command. Please try again.")


if __name__ == "__main__":
    main()
