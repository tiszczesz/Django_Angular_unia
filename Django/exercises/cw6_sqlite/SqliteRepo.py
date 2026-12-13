

import sqlite3
from contextlib import closing

from Student import Student, initial_students


DB_FILE = "students.db"

def table_exists(conn: sqlite3.Connection) -> bool:
    row = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'students'"
    ).fetchone()
    return row is not None

def table_is_empty(conn: sqlite3.Connection) -> bool:
    return conn.execute("SELECT COUNT(*) FROM students").fetchone()[0] == 0

def init_db(conn: sqlite3.Connection) -> None:
    conn.execute(
        """CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            imie TEXT NOT NULL,
            nazwisko TEXT NOT NULL,
            wiek INTEGER NOT NULL,
            kierunek TEXT NOT NULL)"""
    )
    conn.commit()

def save_students(conn: sqlite3.Connection, students: list[Student]) -> None:
    conn.executemany(
        "INSERT INTO students (imie, nazwisko, wiek, kierunek) VALUES (?, ?, ?, ?)",
        [(s.firstname, s.lastname, s.age, s.department) for s in students],
    )
    conn.commit()

def load_students(conn: sqlite3.Connection) -> list[Student]:
    rows = conn.execute(
        "SELECT id, imie, nazwisko, wiek, kierunek FROM students ORDER BY id"
    ).fetchall()
    return [Student(id=r[0], firstname=r[1], lastname=r[2], age=r[3], department=r[4]) for r in rows]

def load_or_initialize_students() -> tuple[list[Student], bool]:
    with closing(sqlite3.connect(DB_FILE)) as conn, conn:
        existed = table_exists(conn)
        init_db(conn)
        initialized = not existed or table_is_empty(conn)
        if initialized:
            save_students(conn, initial_students())
        students = load_students(conn)
    return students, initialized

def insert_student(student: Student) -> None:
    with closing(sqlite3.connect(DB_FILE)) as conn, conn:
        conn.execute(
            "INSERT INTO students (imie, nazwisko, wiek, kierunek) VALUES (?, ?, ?, ?)",
            (student.firstname, student.lastname, student.age, student.department),
        )
        conn.commit()

def delete_student(id:int) ->None:
    with closing(sqlite3.connect(DB_FILE)) as conn, conn:
        conn.execute("DELETE FROM students WHERE id = ?", (id,))
        conn.commit()
