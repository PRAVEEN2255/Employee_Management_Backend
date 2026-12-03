import _sqlite3 as sql
from datetime import date
def employee_find(name,email):
    conn = sql.connect("../DATABASE/employee.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employee WHERE name = ? AND email = ?",(name,email))
    e = cursor.fetchone()
    conn.commit()
    conn.close()
    return e


def employee_insert(employeeID,e_name,email,Age,Department,Salary):
    conn = sql.connect("../DATABASE/employee.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO employee(employeeID,name,email,Age,Department,Salary) VALUES(?,?,?,?,?,?)",
                   (employeeID, e_name, email, Age, Department, Salary))
    print("Employee inserted successfully\n")
    conn.commit()
    conn.close()

def apply_leave(name, email):
    while True:
        print("\n----- Apply Leave -----")
        print("1. Emergence Leave")
        print("2. Sick Leave")
        print("3. Paid Leave")
        print("4.Go Back")
        leave_choice = input("Enter leave type: ")
        if leave_choice == "1":
            leave_type = "Casual Leave"
        elif leave_choice == "2":
            leave_type = "Sick Leave"
        elif leave_choice == "3":
            leave_type = "Paid Leave"
        elif leave_choice == "4":
            break
        else:
            print("Invalid leave type")
            return
        employeeID = input("Enter your employee ID: ")
        Applied_date = input("Enter applying Date (YYYY-MM-DD): ")
        from_date = input("Enter from date (YYYY-MM-DD): ")
        to_date = input("Enter to date (YYYY-MM-DD): ")
        reason = input("Enter reason: ")

        conn = sql.connect("../DATABASE/employee.db")
        cursor = conn.cursor()

        cursor.execute("""
                INSERT INTO employeeLeaves
                (employeeID,name, email,Applied_date, leave_type, from_date, to_date, reason)
                VALUES (?,?,?,?,?,?,?,?)
            """, (employeeID, name, email, Applied_date, leave_type, from_date, to_date, reason))

        conn.commit()
        conn.close()

        print("\nLeave applied successfully!")
        print(f"Leave Type : {leave_type}")
        print(f"From       : {from_date}")
        print(f"To         : {to_date}")
        print(f"Status     : Pending")


def check_leave():
    conn = sql.connect("../DATABASE/employee.db")
    cursor = conn.cursor()
    employee_ID = input("Enter your employee ID: ")
    cursor.execute("""SELECT * FROM employeeLeaves WHERE employeeID = ?""",(employee_ID,))
    curr_leave = cursor.fetchall()
    if not curr_leave:
        print("Leave record not found.")
    else:
        for leave in curr_leave:
            print("\n-------------------------")
            print(f"Request ID  : {leave[0]}")
            print(f"Name        : {leave[1]}")
            print(f"Leave Type  : {leave[4]}")
            print(f"From Date   : {leave[5]}")
            print(f"To Date     : {leave[6]}")
            print(f"Reason      : {leave[7]}")
            print(f"Status      : {leave[8]}")
            print(f"Permission_by : {leave[9]}")
            break
        conn.commit()
        conn.close()

def employee_fields(name,email,employeeID):
    while True:
        print("\n1.Apply Leave")
        print("2.Check Status Leave")
        print("3.Attendance")
        print("4.Check Attendance")
        print("5.Check Tasks")
        print("6.Update Task")
        print("7.Go Back")
        choose = int(input("Enter your choice: "))
        if choose == 1:
            apply_leave(name, email)
        elif choose == 2:
            check_leave()
        elif choose == 3:
            employeeID1 = input("Enter your employee ID: ")
            if employeeID == employeeID1:
                wear_attendance(name,employeeID)
            else:
                print("Invalid employee ID")
        elif choose == 4:
            check_attendance()
        elif choose == 5:
            check_tasks(name)
        elif choose == 6:
            update_task_status(name)
        elif choose == 7:
            break
        else:
            print("Invalid option")


def check_attendance():
    eID = input("Enter your employee ID: ")
    conn = sql.connect("../DATABASE/employee.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT attendance_date, status
        FROM attendance
        WHERE employeeID = ?
        ORDER BY attendance_date DESC
    """, (eID,))
    records = cursor.fetchall()

    if not records:
        print("No attendance records found.")
    else:
        print("\n----- Attendance -----")
        for record in records:
            print(f"Date: {record[0]} | Status: {record[1]}")
    conn.close()

def wear_attendance(name,employeeID):
    conn = sql.connect("../DATABASE/employee.db")
    cursor = conn.cursor()
    today = str(date.today())
    cursor.execute("""
        INSERT INTO attendance
        (employeeID,employee_name, attendance_date, status)
        VALUES (?, ?, ?, ?)
    """, (employeeID,name, today, "Pending"))
    conn.commit()
    conn.close()
    print("Attendance Request Sent Successfully!.")
    print(f"Name: {name}")
    print(f"Date: {today}")
    print("Status: Pending")


def check_tasks(name):

    conn = sql.connect("../DATABASE/employee.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT employeeID, task_title, task_description,
               assigned_by, assigned_date, due_date, status
        FROM tasks
        WHERE employee_name = ?
        ORDER BY id DESC
    """, (name,))

    tasks = cursor.fetchall()

    if not tasks:
        print("No tasks assigned.")

    else:
        print("\n===== My Tasks =====")

        for task in tasks:

            print("\n-------------------------")
            print(f"Task ID     : {task[0]}")
            print(f"Title       : {task[1]}")
            print(f"Description : {task[2]}")
            print(f"Assigned By : {task[3]}")
            print(f"Assigned On : {task[4]}")
            print(f"Due Date    : {task[5]}")
            print(f"Status      : {task[6]}")

    conn.close()




def update_task_status(name):
    print("\n===== Update Task Status =====")
    task_id = input("Enter Task ID: ")

    print("\n1. In Progress")
    print("2. Completed")

    choice = input("Enter your choice: ")

    if choice == "1":
        new_status = "In Progress"

    elif choice == "2":
        new_status = "Completed"

    else:
        print("Invalid choice")
        return

    conn = sql.connect("../DATABASE/employee.db")
    cursor = conn.cursor()

    # Make sure this task belongs to this employee
    cursor.execute("""
        SELECT employeeID FROM tasks
        WHERE employeeID = ? AND employee_name = ?
    """, (task_id, name))

    task = cursor.fetchone()

    if not task:
        print("Task not found.")
        conn.close()
        return

    cursor.execute("""
        UPDATE tasks
        SET status = ?
        WHERE employeeID = ? AND employee_name = ?
    """, (new_status, task_id,name))

    conn.commit()
    conn.close()
    print(f"\nTask status updated to: {new_status}")

