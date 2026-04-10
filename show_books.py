from utils import books

def show_book():
    if len(books) == 0: print("No book available!!!")
    else:
        print("Books available: ")
        for _ in books:
            print(_)