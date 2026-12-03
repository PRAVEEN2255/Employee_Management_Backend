import sqlite3 as sql
from REPOSITORIES.Employee_Management import *

def manager_find(name,email):
    conn = sql.connect("../DATABASE/employee.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM manager WHERE name = ? AND email = ?",
                   (name, email))
    manage1 = cursor.fetchone()
    conn.commit()
    conn.close()
    return manage1


def manager_felids(name):
    while True:
        print("\n1.Create New Employee Account")
        print("2.Leaves Approving")
        print("3.Mark Employee Attendance")
        print("4.Delete Employee Account")
        print("5.Assign Tasks To Employees")
        print("6.Exit")
        choose = int(input("Enter your choice: "))
        if choose == 1:
            employeeID = input("Enter your employee ID: ")
            e_name = input("Enter Employee name: ").capitalize()
            email = input("Enter Employee email address: ").strip().lower()
            Age = int(input("Enter Employee Age: "))
            Department = input("Enter Employee Department: ")
            Salary = int(input("Enter Employee Salary: "))
            employee_insert(employeeID, e_name, email, Age, Department, Salary)
        elif choose == 2:
            leave_approving(name)
        elif choose == 3:
            mark_attendance(name)
        elif choose == 4:
            print("Employee not found.")
        elif choose == 5:
            assign_task(name)
        elif choose == 6:
            break
        else:
            print("Invalid choice.")


def leave_approving(name):
    conn = sql.connect("../DATABASE/employee.db")
    cursor = conn.cursor()
    Apply = input("Enter Today Date (YYYY-MM-DD): ")
    cursor.execute("SELECT * FROM employeeLeaves WHERE Applied_date = ? AND status = ?",(Apply,"Pending"))
    leaves = cursor.fetchall()
    print(leaves)
    if not leaves:
        print("No matching pending leaves applications found.")
        return

    while True:
        print("\nLeave Decision")
        print("1. Approve all")
        print("2. Reject all")
        print("3. Check one by one")
        print("4. Cancel")

        choice = input("Enter choice: ").strip()
        if choice == "1":
            cursor.execute("""
                        UPDATE employeeLeaves
                        SET status = ?, Approved_by_manager = ?
                        WHERE status = ?
                    """, ("Approved", name,"Pending"))

            conn.commit()
            print("All leaves applications approved successfully.")
            break

        elif choice == "2":
            cursor.execute("""
                        UPDATE employeeLeaves
                        SET status = ?, Approved_by_manager = ?
                        WHERE status = ?
                    """, ("Rejected", name, "Pending"))

            conn.commit()
            print("All leaves applications rejected successfully.")
            break

        elif choice == "3":
            for leave in leaves:
                print("\n-------------------------")
                print(f"Request ID  : {leave[0]}")
                print(f"Name        : {leave[1]}")
                print(f"Leave Type  : {leave[4]}")
                print(f"From Date   : {leave[5]}")
                print(f"To Date     : {leave[6]}")
                print(f"Reason      : {leave[7]}")

                decision = input(
                    "Enter A to approve, R to reject, or S to skip: "
                ).strip().upper()

                if decision == "A":
                    status = "Approved"
                elif decision == "R":
                    status = "Rejected"
                elif decision == "S":
                    continue
                else:
                    print("Invalid choice. Leave request skipped.")
                    continue

                cursor.execute("""
                            UPDATE employeeLeaves
                            SET status = ?, Approved_by_manager = ?
                            WHERE request_id = ? AND status = ?
                        """, (status, name, leave[0], "Pending"))

                print(f"Leave request id : {leave[0]}")
                print(f"Staus :{status.lower()}.")
                print(f"Permission by   : {leave[8]} Manager")

            conn.commit()
            break

        elif choice == "4":
            print("No changes made.")
            break
        else:
            print("Invalid choice. Please try again.")
        conn.close()





def mark_attendance(name):
    conn = sql.connect("../DATABASE/employee.db")
    cursor = conn.cursor()
    today = input("Enter Today Date (YYYY-MM-DD): ")
    cursor.execute("""
            SELECT * FROM attendance
            WHERE  attendance_date = ?
        """, (today,))
    existing = cursor.fetchall()
    if not existing   :
        print("No matching pending leaves applications found.")
        return
    while True:
        print("\n----- Attendance -----")
        print("1. Present all")
        print("2. Absent all")
        print("3. Check one by one")
        print("4. Cancel")

        choice = input("Enter choice: ").strip()
        if choice == "1":
            cursor.execute(""" UPDATE attendance
                                   SET status = ?, manager_name = ?
                                            WHERE status = ?
                                        """, ("Present", name, "Pending"))


            conn.commit()
            print("All Present applications Marked successfully.")
            break

        elif choice == "2":
            cursor.execute(""" UPDATE attendance
                                               SET status = ?, manager_name = ?
                                                        WHERE status = ?
                                                    """, ("Absent", name, "Pending"))
            conn.commit()
            print("All Absent applications Marked successfully.")
            break

        elif choice == "3":
            for leave in existing:
                print("\n-------------------------")
                print(f"employee ID  : {leave[0]}")
                print(f"Name        : {leave[1]}")

                decision = input(
                    "Enter A to Absent, P to Present, or S to skip: "
                ).strip().upper()

                if decision == "A":
                    status = "Absent"
                elif decision == "P":
                    status = "Present"
                elif decision == "S":
                    continue
                else:
                    print("Invalid choice. Leave request skipped.")
                    continue

                cursor.execute(""" UPDATE attendance SET status = ?, manager_name = ?
                                        WHERE status = ?""", (status, name, "Pending"))

                print(f"employeeID : {leave[0]}")
                print(f"Staus :{status.lower()}.")
                print(f"Marked by   : {leave[4]} Manager")

            conn.commit()
            break

        elif choice == "4":
            print("No changes made.")
            break
        else:
            print("Invalid choice. Please try again.")
        conn.close()

from datetime import date


def assign_task(name):

    print("\n===== Assign Task =====")
    employeeID = input("Enter employee ID: ")
    employee_name = input("Enter employee name: ").capitalize()
    task_title = input("Enter task title: ")
    task_description = input("Enter task description: ")
    due_date = input("Enter due date (YYYY-MM-DD): ")

    assigned_date = str(date.today())

    conn = sql.connect("../DATABASE/employee.db")
    cursor = conn.cursor()

    # Check employee exists
    cursor.execute("""
        SELECT * FROM employee
        WHERE employeeID = ? AND name = ?
    """, (employeeID,employee_name))

    employee = cursor.fetchone()

    if not employee:
        print("Employee does not exist.")
        conn.close()
        return

    cursor.execute("""
        INSERT INTO tasks (employeeID,employee_name,
            task_title,task_description,assigned_by,
            assigned_date,due_date,status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        employeeID,employee_name,task_title,
        task_description,name,assigned_date,
        due_date,"Pending"
    ))

    conn.commit()
    conn.close()

    print("\nTask assigned successfully!")
    print(f"Employee : {employee_name}")
    print(f"Task     : {task_title}")
    print(f"Due Date : {due_date}")
    print("Status   : Pending")