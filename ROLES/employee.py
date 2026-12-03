from REPOSITORIES.Employee_Management import employee_find,employee_fields
def employee_verification():
    while True:
        employeeID = input("Enter your employeeID: ")
        name = input("Enter Your Name: ").capitalize()
        email = input("Enter Your Email: ").strip().lower()
        if "@" in email and ".com" in email:
            found = employee_find(name,email)
            if found:
                print(f"name :{name}\nemail  : {email}\n")
                employee_fields(name,email,employeeID)
            else:
                print("Employee does not exist")
            break
        else:
            print("Please enter a valid email address")

            