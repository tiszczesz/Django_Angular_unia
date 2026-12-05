class Book:
    #konstruktor
    def __init__(self,id,title,author,year=2000,price=10.99):
        self.id = id
        self.title = title
        self.author = author
        self.year = year
        self.price = price

    #informacje o książce
    def show(self):
        return f"ID: {self.id}, Tytuł: {self.title}, Autor: {self.author}, Rok wydania: {self.year}, Cena: {self.price} zł"