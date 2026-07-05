import os

FILE_NAME = "users.txt"


def register():
    username = input("\nEnter Username: ")
    password = input("Enter Password: ")

    # Check if user already exists
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            users = file.readlines()
            for user in users:
                stored_username = user.strip().split(",")[0]
                if username == stored_username:
                    print("\n❌ Username already exists!")
                    return

    with open(FILE_NAME, "a") as file:
        file.write(f"{username},{password}\n")

    print("\n✅ Registration Successful!")


def login():
    username = input("\nEnter Username: ")
    password = input("Enter Password: ")

    if not os.path.exists(FILE_NAME):
        print("\n❌ No registered users found!")
        return

    with open(FILE_NAME, "r") as file:
        users = file.readlines()

    for user in users:
        stored_username, stored_password = user.strip().split(",")

        if username == stored_username and password == stored_password:
            print("\n✅ Login Successful!")
            print(f"Welcome, {username}!")
            return

    print("\n❌ Invalid Username or Password!")


while True:
    print("\n" + "=" * 40)
    print("       SIMPLE LOGIN SYSTEM")
    print("=" * 40)
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        register()

    elif choice == "2":
        login()

    elif choice == "3":
        print("\nThank you for using Login System!")
        break

    else:
        print("\n❌ Invalid Choice!")