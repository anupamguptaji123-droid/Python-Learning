# write a library class with no_of_books and books as two instance variables. Write a program to create a library class and show how you can print all books using different methods. show that your program doesn't persist the books after teh program is stopped!


class Library:
  def __init__(self):
    self.noBooks = 0
    self.books = []

  def addBook(self, book):
    self.books.append(book)
    self.noBooks = len(self.books)

  def showInfo(self):
    print(f"The library has {self.noBooks} books. The books are")
    for book in self.books:
      print(book)

l1 = Library()
l1.addBook("Good girl")
l1.addBook("Gita")
l1.addBook("Bad girl")
l1.showInfo()