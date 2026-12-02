users = {}


def signin():
    print("\n--- Create Account ---")
    username = input("Enter username: ")

    if username in users:
        print("Username already exists!")
        return

    password = input("Enter password: ")
    users[username] = password

    print("Account created successfully!")


def login():
    print("\n--- Login ---")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username not in users:
        print("Account does not exist!")
    elif users[username] == password:
        print("Login successful! Welcome", username)
    else:
        print("Incorrect password!")


while True:
    print("\n===== Login & Registration System =====")
    print("1. Sign In (Create Account)")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        signin()
    elif choice == "2":
        login()
    elif choice == "3":
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")
