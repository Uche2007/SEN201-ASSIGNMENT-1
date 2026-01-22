import sqlite3

DATABASE = "scrs.db"

def connect_db():
    return sqlite3.connect(DATABASE)

def create_tables():
    db = connect_db()
    cursor = db.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        matric_number TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS courses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_code TEXT,
        course_title TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS registrations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        course_id INTEGER
    )
    """)

    db.commit()
    db.close()

def add_course():
    code = input("Enter course code: ")
    title = input("Enter course title: ")

    db = connect_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO courses (course_code, course_title) VALUES (?, ?)",
        (code, title)
    )
    db.commit()
    db.close()
    print("Course added successfully.")

def view_courses():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM courses")
    courses = cursor.fetchall()
    db.close()

    if not courses:
        print("No courses available.")
    else:
        for c in courses:
            print(f"{c[0]}. {c[1]} - {c[2]}")

def register_student():
    name = input("Enter student name: ")
    matric = input("Enter matric number: ")

    db = connect_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO students (name, matric_number) VALUES (?, ?)",
        (name, matric)
    )
    student_id = cursor.lastrowid

    cursor.execute("SELECT * FROM courses")
    courses = cursor.fetchall()

    if not courses:
        print("No courses available. Ask admin to add courses.")
        db.close()
        return

    print("Available courses:")
    for c in courses:
        print(f"{c[0]}. {c[2]}")

    course_id = int(input("Select course ID: "))

    cursor.execute(
        "INSERT INTO registrations (student_id, course_id) VALUES (?, ?)",
        (student_id, course_id)
    )

    db.commit()
    db.close()
    print("Student registered successfully.")

def view_registrations():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("""
        SELECT students.name, students.matric_number, courses.course_title
        FROM registrations
        JOIN students ON registrations.student_id = students.id
        JOIN courses ON registrations.course_id = courses.id
    """)
    records = cursor.fetchall()
    db.close()

    if not records:
        print("No registrations found.")
    else:
        for r in records:
            print(f"Name: {r[0]}, Matric: {r[1]}, Course: {r[2]}")

def main_menu():
    create_tables()

    while True:
        print("\nSTUDENT COURSE REGISTRATION SYSTEM (SCRS)")
        print("1. Add Course (Admin)")
        print("2. View Courses")
        print("3. Register Student")
        print("4. View Registrations")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_course()
        elif choice == "2":
            view_courses()
        elif choice == "3":
            register_student()
        elif choice == "4":
            view_registrations()
        elif choice == "5":
            print("Exiting system...")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main_menu()
