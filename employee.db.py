import sqlite3 as sql
conn = sql.connect("employee.db")
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS employee(
               employeeID TEXT PRIMARY KEY,
               name TEXT NOT NULL,
               email TEXT NOT NULL,
                Age INTEGER NOT NULL,
                Department TEXT NOT NULL,
                Salary INTEGER NOT NULL
                )''')

# Manager Table

cursor.execute('''CREATE TABLE IF NOT EXISTS manager(
               id INTEGER PRIMARY KEY,
               name TEXT NOT NULL,
               email TEXT NOT NULL,
               Age INTEGER NOT NULL,
               Salary INTEGER NOT NULL,
               Department TEXT NOT NULL
               )''')
cursor.execute('''INSERT INTO manager(name,email,Age,Salary,Department) VALUES(?,?,?,?,?)''',
              ("Praveen","praveen@gmail.com",22,50000,"Software Engineer Manager"))
cursor.execute('''INSERT INTO manager(name,email,Age,Salary,Department) VALUES(?,?,?,?,?)''',
               ("Ganesha","ganesha@gmail.com",23,50000,"Software Engineer Manager"))



cursor.execute('''CREATE TABLE IF NOT EXISTS employeeLeaves(
               employeeID TEXT NOT NULL,
               name TEXT NOT NULL,
               email TEXT NOT NULL,  
               Applied_date DATE NOT NULL,
               Leave_type TEXT NOT NULL,
               from_date TEXT NOT NULL,
               to_date TEXT NOT NULL,
               reason TEXT,
               status TEXT DEFAULT 'Pending',
               Approved_by_manager TEXT
               
               )''')
#cursor.execute("ALTER TABLE employeeLeaves ALTER COLUMN Approved_by_manager DROP NOT NULL")
#cursor.execute("""ALTER TABLE employeeLeaves ADD COLUMN Approved_by_manager TEXT """)

cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    employeeID TEXT,
    employee_name TEXT NOT NULL,
    attendance_date TEXT NOT NULL,
    status TEXT DEFAULT 'Pending',
    manager_name TEXT
)
""")
#cursor.execute("""ALTER TABLE attendance ADD COLUMN manager_name TEXT """)
#cursor.execute("ALTER TABLE attendance ALTER COLUMN manager_name DROP NOT NULL")
#cursor.execute("ALTER TABLE attendance ALTER COLUMN employeeID DROP NOT NULL")


cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    employeeID TEXT,
    employee_name TEXT NOT NULL,
    task_title TEXT NOT NULL,
    task_description TEXT,
    assigned_by TEXT NOT NULL,
    assigned_date TEXT NOT NULL,
    due_date TEXT,
    status TEXT DEFAULT 'Pending'
)
""")

conn.commit()
cursor.close()
