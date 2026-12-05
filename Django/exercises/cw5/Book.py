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

    @staticmethod
    def getFromJson(jsonData):
        return Book(
            id=jsonData['id'],
            title=jsonData['title'],
            author=jsonData['author'],
            year=jsonData.get('year', 2000),
            price=jsonData.get('price', 10.99)
        )
    def __str__(self):
        return self.show()
    def bookToJson(self):
        return {
            'id': self.id,
            'title': self.title,
            'author': self.author,
            'year': self.year,
            'price': self.price
        }