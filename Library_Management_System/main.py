class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True

    def display_book(self):
        status = "Available" if self.available else "Issued"
        print(f"ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Status: {status}")


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.title}' added successfully.")

    def remove_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                self.books.remove(book)
                print(f"Book '{book.title}' removed successfully.")
                return
        print("Book ID not found!")

    def display_books(self):
        print("\nLibrary Books:")
        for book in self.books:
            book.display_book()

    def issue_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if book.available:
                    book.available = False
                    print(f"Book '{book.title}' issued successfully.")
                else:
                    print("Book already issued!")
                return
        print("Book ID not found!")

    def return_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if not book.available:
                    book.available = True
                    print(f"Book '{book.title}' returned successfully.")
                else:
                    print("Book was not issued!")
                return
        print("Book ID not found!")


# ====== Demo ======
library = Library()

# Adding books
book1 = Book(101, "Python Basics", "Aarav")
book2 = Book(102, "Advanced Python", "Riya")
book3 = Book(103, "Data Structures", "Kiwi")

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

# Display all books
library.display_books()

# Issue a book
library.issue_book(102)

# Display updated books
library.display_books()

# Return a book
library.return_book(102)

# Remove a book
library.remove_book(101)

# Display final books
library.display_books()
