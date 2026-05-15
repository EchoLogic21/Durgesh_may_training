books = {}
taken = []
users = set()

def add(id, title, author, year):
    books[id]=(title, author, year)

def borrow(id):

    if id in books and id not in taken:
        taken.append(id)
        print("Book borrowed")

    else:
        print("Book not available")

def give_back(id):

    if id in taken:
        taken.remove(id)
        print("Book returned")

    else:
        print("Book not borrowed")

def register(id):
    users.add(id)

def show():

    print("\nAvailable Books:")

    for id in books:

        if id not in taken:

            title, author, year = books[id]
            print(id, "-", title, "-", author, "-", year)

add(1, "Python", "John", 2020)
add(2, "Java", "Alice", 2019)
add(3, "C++", "David", 2021)
add(4, "DBMS", "Mark", 2018)

register(101)
register(102)
register(101)

borrow(1)
borrow(3)

give_back(1)

show()