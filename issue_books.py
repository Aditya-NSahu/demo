from utils import *

def issue_book():
    if len(books) == 0: print("No book available!!!")
    else:
        book_name = input("Enter book name to be issued: ").strip().upper()
        if book_name in books:
            books.remove(book_name)
            issued_books.append(book_name)
            print(f"Book - {book_name} issued successfully.")
        else:   print("Book not available!!!")