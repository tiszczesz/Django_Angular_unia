import json
from Book import Book

def lastId(books):
    if len(books)==0:
        return 0
    lastId = books[0].id
    for b in books:
        if b.id>lastId:
            lastId = b.id
    return lastId
def BookInput(data):
    title = input("Podaj tytuł: ")
    author = input("Podaj autora: ")
    year = int(input("Podaj rok: "))
    price = float(input("Podaj cenę: "))
    return Book(lastId(data)+1,title,author,year,price)

def loadFromFile(filename):
    with open(filename,'r',encoding='utf-8') as file:
        return file.read()
def saveToFile(filename,content):
    with open(filename,'w',encoding='utf-8') as file:
        file.write(content)

def booksToJson(filename,books):
    data_books = [b.bookToJson() for b in books]
    jsonData = json.dumps(data_books,indent=4)
    saveToFile(filename,jsonData)

booksContent = loadFromFile("books.json")
data_books = [item for item in json.loads(booksContent)]
booksList = []
for item in data_books:
    booksList.append(Book.getFromJson(item))

choice = input("Czy dodać książkę (t/n): ")
if choice.lower()=='t':
    b = BookInput(booksList)
    booksList.append(b)

[print(b) for b in booksList]
booksToJson("books2.json",booksList)
