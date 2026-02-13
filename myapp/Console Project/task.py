import os

FILE_NAME = "users.txt"

def show_menu():
    print("\n--- LOGIN & REGISTRATION SYSTEM ---")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

def register():
    username = input("Enter new username: ")
    password = input("Enter new password: ")

    if user_exists(username):
        print("❌ Username already exists. Try another.")
        return

    with open(FILE_NAME, "a") as file:
        file.write(f"{username},{password}\n")

    print("✅ Registration successful!")

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    with open(FILE_NAME, "r") as file:
        for line in file:
            stored_user, stored_pass = line.strip().split(",")

            if stored_user == username and stored_pass == password:
                print("✅ Login successful! Welcome,", username)
                return

    print("❌ Invalid username or password.")

def user_exists(username):
    if not os.path.exists(FILE_NAME):
        return False

    with open(FILE_NAME, "r") as file:
        for line in file:
            stored_user, _ = line.strip().split(",")
            if stored_user == username:
                return True
    return False

# Create file if it doesn't exist
if not os.path.exists(FILE_NAME):
    open(FILE_NAME, "w").close()

# Main Loop
while True:
    show_menu()
    choice = input("Choose an option (1-3): ")

    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        print("👋 Goodbye!")
        break
    else:
        print("❌ Invalid choice. Try again.")
