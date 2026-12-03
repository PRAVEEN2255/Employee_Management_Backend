from REPOSITORIES.Manager_Management import *

def manager():
    while True:
        name=input("Please enter your name: ").capitalize()
        email=input("Please enter your email address: ").strip().lower()
        if "@" in email and ".com" in email:
            found = manager_find(name, email)
            if found:
                print(f"Name : {name}\nEmail  : {email}\n")
                manager_felids(name)
            else:
                print("Manager does not exist")
            break
        else:
            print("Please enter a valid email address")
