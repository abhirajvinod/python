library = {}
def add_book(book):
    library[book] = "Available"
def issue_book(book):
    if library.get(book) == "Available":
        library[book] = "Issued"
    else:
        print("Book not available")
def return_book(book):
    if book in library:
        library[book] = "Available"
def search_book(book):
    print(book, ":", library.get(book, "Not found"))
add_book("Python")
add_book("C Programming")
issue_book("Python")
search_book("Python")
return_book("Python")
search_book("Python")