# Simple Bank System (Console Based)

balance = 0



while True:
    show_menu()
    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        print(f"Your current balance is: ₹{balance}")

    elif choice == "2":
        amount = float(input("Enter amount to deposit: ₹"))
        if amount > 0:
            balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid amount!")

    elif choice == "3":
        amount = float(input("Enter amount to withdraw: ₹"))
        if amount > balance:
            print("Insufficient balance!")
        elif amount <= 0:
            print("Invalid amount!")
        else:
            balance -= amount
            print(f"₹{amount} withdrawn successfully.")

    elif choice == "4":
        print("Thank you for using the bank system ")
        break

    else:
        print("Invalid choice! Please select 1-4.")
# Bank System with Login (Beginner Friendly)

accounts = {}

def create_account():
    acc_no = input("Enter new account number: ")
    if acc_no in accounts:
        print("Account already exists!")
        return

    name = input("Enter your name: ")
    pin = input("Set 4-digit PIN: ")
    balance = 0

    accounts[acc_no] = {
        "name": name,
        "pin": pin,
        "balance": balance
    }

    print("Account created successfully ✅")

def login():
    acc_no = input("Enter account number: ")
    pin = input("Enter PIN: ")

    if acc_no in accounts and accounts[acc_no]["pin"] == pin:
        print(f"\nWelcome, {accounts[acc_no]['name']} 👋")
        return acc_no
    else:
        print("Invalid account number or PIN ❌")
        return None

def bank_menu(acc_no):
    while True:
        print("\n5. Check Balance")
        print("6. Deposit")
        print("7. Withdraw")
        print("8. Logout")

        choice = input("Choose option: ")

        if choice == "5":
            print("Balance:", accounts[acc_no]["balance"])

        elif choice == "6":
            amount = float(input("Enter deposit amount: "))
            accounts[acc_no]["balance"] += amount
            print("Money deposited ✔️")

        elif choice == "7":
            amount = float(input("Enter withdraw amount: "))
            if amount > accounts[acc_no]["balance"]:
                print("Insufficient balance ❌")
            else:
                accounts[acc_no]["balance"] -= amount
                print("Money withdrawn ✔️")

        elif choice == "8":
            print("Logged out 👋")
            break

        else:
            print("Invalid option!")


