
import sqlite3

DB_NAME = "study_tutor.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Notes table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT NOT NULL UNIQUE,
            content TEXT NOT NULL
        )
    """)

    # Quiz results table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quiz_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            topic TEXT NOT NULL,
            score INTEGER NOT NULL,
            total INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Chat messages table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            role TEXT NOT NULL,
            message TEXT NOT NULL,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Study topics
    notes = [

        # Python
        (
            "Python Decorators",
            "A decorator is a Python function that modifies another function without changing its original code. Decorators commonly use the @decorator syntax."
        ),
        (
            "Python Functions",
            "Functions are reusable blocks of code. They are defined using the def keyword. Functions can accept parameters and return values."
        ),
        (
            "Python Loops",
            "Python provides for and while loops. A for loop iterates over a sequence, while a while loop repeats as long as a condition is true."
        ),
        (
            "Python Basics",
            "Python is a high-level programming language. Basic concepts include variables, data types, operators, conditions and input/output."
        ),
        (
            "Object Oriented Programming",
            "Object-oriented programming organizes code using classes and objects. Its main principles include encapsulation, inheritance, polymorphism and abstraction."
        ),

        # Mathematics
        (
            "Topology",
            "Topology is a branch of mathematics that studies properties of spaces preserved under continuous transformations. Important concepts include open sets, closed sets, continuity, compactness and connectedness."
        ),
        (
            "Set Theory",
            "Set theory studies collections of objects. Important concepts include subsets, union, intersection, complement and Cartesian products."
        ),
        (
            "Limits",
            "A limit describes the value a function approaches as its input approaches a particular point. Limits are fundamental to calculus."
        ),
        (
            "Derivatives",
            "A derivative measures the instantaneous rate of change of a function. It represents the slope of a tangent line."
        ),
        (
            "Integration",
            "Integration is used to calculate accumulated quantities and areas under curves. It is closely related to differentiation."
        ),
        (
            "Linear Algebra",
            "Linear algebra studies vectors, matrices and systems of linear equations. Important topics include determinants, eigenvalues and eigenvectors."
        ),
        (
            "Probability",
            "Probability measures how likely an event is to occur. Its values range from 0 to 1. Important concepts include sample spaces and conditional probability."
        ),
        (
            "Statistics",
            "Statistics involves collecting, organizing, analyzing and interpreting data. Important concepts include mean, median, mode and standard deviation."
        ),
        (
            "Differential Equations",
            "Differential equations are equations involving unknown functions and their derivatives. They are used to model changing systems."
        ),
        (
            "Functions",
            "A mathematical function maps each element of a domain to exactly one element of a codomain. Important concepts include domain, range, injective, surjective and bijective functions."
        ),

        # Computer Science
        (
            "Data Structures",
            "Data structures organize and store data efficiently. Examples include arrays, linked lists, stacks, queues, trees and graphs."
        ),
        (
            "Algorithms",
            "An algorithm is a finite sequence of steps used to solve a problem. Important concepts include searching, sorting and time complexity."
        ),
        (
            "Database Management Systems",
            "A database management system stores, organizes and retrieves data. Important concepts include tables, primary keys, foreign keys, SQL and normalization."
        ),
        (
            "Machine Learning",
            "Machine Learning enables computers to learn patterns from data. Its main types include supervised, unsupervised and reinforcement learning."
        ),
        (
            "Artificial Intelligence",
            "Artificial Intelligence focuses on building systems that perform tasks requiring human-like intelligence, such as reasoning, learning and problem-solving."
        ),
        (
            "Natural Language Processing",
            "Natural Language Processing enables computers to understand, process and generate human language. Applications include chatbots, translation and sentiment analysis."
        ),
        (
            "Computer Networks",
            "Computer networks connect devices to share information and resources. Important concepts include IP addresses, protocols, routers, TCP and UDP."
        ),
        (
            "Operating Systems",
            "An operating system manages computer hardware and software resources. Its responsibilities include process management, memory management and file management."
        )
    ]

    # Insert topics without duplicating existing records
    cursor.executemany(
        """
        INSERT OR IGNORE INTO notes (topic, content)
        VALUES (?, ?)
        """,
        notes
    )

    conn.commit()
    conn.close()

    print("Database initialized successfully!")


if __name__ == "__main__":
    init_db()