from ROLES.employee import employee_verification
from ROLES.Manager import *

print("=========================================")
print(" Welcome TO Employee Management System ")
print("=========================================\n")
while True:
    print("\n1.Employee Account")
    print("2.Manager Account")
    print("3.Exit\n")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        employee_verification()
    elif choice == 2:
        manager()
    elif choice == 3:
        break
    else:
        print("Please enter a valid choice")