from Book import Book
def lastId(books):
    if len(books)==0:
        return 0
    lastId = books[0].id
    for b in books:
        if b.id>lastId:
            lastId = b.id
    return lastId
books = [
    Book(1,"ksiązka 1","autor 1",2023),
    Book(2,"ksiązka 2","autor 2",2021,45.90),
    Book(3,"ksiązka 3","autor 3",2019,38.99),
    ]
def BookInput(data = books):
    title = input("Podaj tytuł: ")
    author = input("Podaj autora: ")
    year = int(input("Podaj rok: "))
    price = float(input("Podaj cenę: "))
    return Book(lastId(data)+1,title,author,year,price)
    #pytanie o tytuł autora rok i cene
    #zwrócenie nowej ksiązki
books.append(BookInput())
[print(b.show()) for b in books]
print(f"najwieksze id: {lastId(books)}")

