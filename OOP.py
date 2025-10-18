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
        if amount > 0 and amount <= self.balance:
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

accounts = []

def search_accounts(username):
    for account in accounts:
        if account.username == username:
            return account
    return None
