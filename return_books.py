from utils import *

def return_book():
    if len(issued_books) != 0:  
        book_name = input("Enter book name to be returned: ").strip().upper()
        if book_name in issued_books:
            issued_books.remove(book_name)
            books.append(book_name)
        else:
            print("BLABLABLABLA.....")
    else:
        print("Not issued")