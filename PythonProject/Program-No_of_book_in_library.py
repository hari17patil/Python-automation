#calculate no of books in lib and print the name of book
class Library:
    def __init__(self):
        self.no_of_books= 0
        self.books= []

    def add_book(self, books):
        self.books.append(books)
        self.no_of_books = len(self.books)

    def show_book(self):
        print(f"total numbers of book in librabry is: {self.no_of_books}\nBook are:")
        for books in self.books:
            print(books)

l1 = Library()
l1.add_book("Harry potter")
l1.add_book("Automic hobbits")
l1.show_book()