from dataclasses import dataclass


@dataclass
class Student:
    firstname: str
    lastname: str
    age: int
    department: str
    id:int | None = None
    def __str__(self):
        return f"{self.id:>3} | {self.firstname:<10} {self.lastname:<12} | {self.age:>3} | {self.department}"

def initial_students():
    return [
        Student("Anna", "Kowalska", 20, "Informatyka"),
        Student("Jan", "Nowak", 22, "Matematyka"),
        Student("Piotr", "Wiśniewski", 21, "Fizyka"),
        Student("Maria", "Wójcik", 19, "Informatyka"),
        Student("Tomasz", "Kamiński", 23, "Chemia"),
        Student("Katarzyna", "Lewandowska", 20, "Biologia"),
        Student("Michał", "Zieliński", 22, "Informatyka"),
        Student("Ewa", "Szymańska", 21, "Matematyka"),
        Student("Paweł", "Dąbrowski", 24, "Fizyka"),
        Student("Agnieszka", "Kozłowska", 19, "Chemia"),
    ]