import sqlite3

DATABASE = "students.db"


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_connection()
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL
        )
        """
    )
    connection.commit()
    connection.close()


def add_student(name, email):
    connection = get_connection()
    cursor = connection.execute(
        "INSERT INTO students (name, email) VALUES (?, ?)",
        (name, email),
    )
    connection.commit()
    student_id = cursor.lastrowid
    connection.close()
    return student_id


def get_all_students():
    connection = get_connection()
    rows = connection.execute(
        "SELECT id, name, email FROM students ORDER BY id"
    ).fetchall()
    connection.close()
    return [dict(row) for row in rows]


def get_student(student_id):
    connection = get_connection()
    row = connection.execute(
        "SELECT id, name, email FROM students WHERE id = ?",
        (student_id,),
    ).fetchone()
    connection.close()
    return dict(row) if row else None


def update_student(student_id, name, email):
    connection = get_connection()
    cursor = connection.execute(
        "UPDATE students SET name = ?, email = ? WHERE id = ?",
        (name, email, student_id),
    )
    connection.commit()
    updated = cursor.rowcount > 0
    connection.close()
    return updated


def delete_student(student_id):
    connection = get_connection()
    cursor = connection.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,),
    )
    connection.commit()
    deleted = cursor.rowcount > 0
    connection.close()
    return deleted
