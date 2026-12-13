from Student import Student
from SqliteRepo import delete_student, insert_student, load_or_initialize_students


def main() -> None:
    students, initialized = load_or_initialize_students()
    if initialized:
        print("Zapisano 10 początkowych studentów do bazy.")
    print("Studenci odczytani z bazy:")
    for student in students:
        print(student)

    choice = input("Czy dodać nowego studenta (t/n): ")
    if choice.lower() == "t":
        firstname = input("Podaj imię: ")
        lastname = input("Podaj nazwisko: ")
        age = int(input("Podaj wiek: "))
        department = input("Podaj kierunek: ")
        new_student = Student(firstname, lastname, age, department)
        insert_student(new_student)
        print("Dodano nowego studenta do bazy.")
    choice = input("Czy chcesz usunąć wybranego studenta (t/n): ")
    if choice.lower()=='t':
        id = int(input("Podaj ID studenta do usunięcia: "))
        delete_student(id)
        print(f"Usunięto studenta o ID {id} z bazy.")

if __name__ == "__main__":
    main()