students_table = """
    CREATE TABLE IF NOT EXISTS students  (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL
    )
"""

insert_student = 'INSERT INTO students(name, age) VALUES (?, ?)'

select_student = 'SELECT * FROM students'

update_student = 'UPDATE students SET name = ? WHERE id = ?'

delete_student = 'DELETE FROM students WHERE id = ?'