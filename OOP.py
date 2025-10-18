class Account:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.balance = 0

    def view_account(self):
        print("Account name: " + self.username)
        print("Account balance: " + str(self.balance))

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
        elif amount <= 0:
            print("Invalid amount.")
        else:
            print("Insufficient balance.")
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
        elif amount <= 0:
            print("Invalid amount.")
        else:
            print("Insufficient balance.")

    def transfer(self, amount, target_account):
        if target_account == self:
            print("Cannot transfer to the same account.")
        elif search_accounts(target_account.username) is None:
            print("The target account doesn't exist")
        else:
            if amount > 0 and amount <= self.balance:
                self.balance -= amount
                target_account.balance += amount
                print("The amount of " + str(amount) + " has been transferred to: " + target_account.username)
            elif amount <= 0:
                print("Invalid amount.")
            else:
                print("Insufficient balance.")

prompt = """
1. Login to an existing account
2. Register a new account
3. View account details
4. Deposit money
5. Withdraw money
6. Transfer money to another account
7. Logout
8. Exit
"""

admin_prompt = """
1. Register a new account
2. View account details
3. Deposit money
4. Withdraw money
5. Transfer money to another account
6. Logout
7. Exit
"""
accounts = []
logged_in = False
current_account = None
admin_account = Account("admin", "admin123")
accounts.append(admin_account)

def search_accounts(username):
    for account in accounts:
        if account.username == username:
            return account
    return None

def login():
    global logged_in, current_account
    username = input("\nEnter a username: ").strip().lower()
    password = input("\nEnter a password: ").strip()
    account = search_accounts(username)
    if account and account.password == password:
        logged_in = True
        current_account = account
        print("Logged in successfully.")
    else:
        print("Invalid credentials")

#No user features implemented, so anyone can register an account
def register_account():
    username = input("Enter a username: ").strip().lower()
    password = input("Enter a password: ").strip()
    if search_accounts(username) is None:
        new_account = Account(username, password)
        accounts.append(new_account)
        print("Account created successfully.")
    else:
        print("Username already exists.")

def view_account_info():
    print("\nAccount information: ")
    print("\n------------------------")
    print("Username: " + current_account.username)
    print("Balance: " + str(current_account.balance))

def deposit():
    deposit_amount = input ("Enter amount to deposit: ")
    current_account.deposit(float(deposit_amount))
    print("Deposit successful.")

def withdraw():
    deposit_amount = input ("Enter amount to withdraw: ")
    current_account.withdraw(float(withdraw_amount))
    print("Withdraw successful.")

def transfer():
    target_username = input("Enter the target account username: ").strip().lower()
    target_account = search_accounts(target_username)
    if target_account:
        transfer_amount = input("Enter amount to transfer: ")
        current_account.transfer(float(transfer_amount), target_account)

while True:
    print(prompt)
    choice = input("Select an option: ")
    if choice == "1":
        login()
        while logged_in:
            print(admin_prompt)
            logged_in_choice = input("Select an option: ")
            if logged_in_choice == "1":
                register_account()
            elif logged_in_choice == "2":
                view_account_info()
            elif logged_in_choice == "3":
                deposit()
            elif logged_in_choice == "4":
                withdraw()
            elif logged_in_choice == "5":
                transfer()
            elif logged_in_choice == "6":
                logged_in = False
                print("Logged out.")
            elif logged_in_choice == "7":
                exit()
            else:
                print("Invalid option.")
    elif choice == "8":
        exit()
    else:
        print("Please login first.")