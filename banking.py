import time

accounts = {}
def create_account():
    acc = input("Account Number: ")
    if acc in accounts:
        print("Account already exists")
        return

    name = input("Account Holder Name: ")
    pin = input("Set 4-digit PIN: ")

    accounts[acc] = {
        "name": name,
        "pin": pin,
        "balance": 0,
        "history": []
    }
    print("Account created successfully")
def login():
    acc = input("Account Number: ")
    pin = input("Enter PIN: ")

    if acc in accounts and accounts[acc]["pin"] == pin:
        print("Login successful")
        return acc
    else:
        print("Invalid account or PIN")
        return None
def deposit(acc):
    amt = int(input("Enter deposit amount: "))
    if amt > 0:
        accounts[acc]["balance"] += amt
        accounts[acc]["history"].append(
            ("Deposit", amt, time.ctime())
        )
        print("Amount deposited")
    else:
        print("Invalid amount")

def withdraw(acc):
    amt = int(input("Enter withdrawal amount: "))
    if amt <= accounts[acc]["balance"]:
        accounts[acc]["balance"] -= amt
        accounts[acc]["history"].append(
            ("Withdraw", amt, time.ctime())
        )
        print("Amount withdrawn")
    else:
        print("Insufficient balance")

def check_balance(acc):
    print("Current Balance:", accounts[acc]["balance"])

def transaction_history(acc):
    if not accounts[acc]["history"]:
        print("No transactions yet")
        return

    print("\n--- Transaction History ---")
    for h in accounts[acc]["history"]:
        print(h)

def user_menu(acc):
    while True:
        print("""
1. Deposit
2. Withdraw
3. Check Balance
4. Transaction History
5. Logout
""")
        choice = input("Enter choice: ")

        if choice == "1":
            deposit(acc)
        elif choice == "2":
            withdraw(acc)
        elif choice == "3":
            check_balance(acc)
        elif choice == "4":
            transaction_history(acc)
        elif choice == "5":
            print("Logged out")
            break
        else:
            print("Invalid choice")

while True:
    print("""----------------WELCOME TO OUR BANK ----------------
1. Create Account
2. Login
3. Exit
""")
    ch = input("Enter choice: ")

    if ch == "1":
        create_account()
    elif ch == "2":
        acc = login()
        if acc:
            user_menu(acc)
    elif ch == "3":
        print("Thank you for using the bank system")
        break
    else:
        print("Invalid choice")