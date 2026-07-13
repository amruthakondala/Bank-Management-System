class Account:

    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name = name
        self.balance = balance
        self.transactions = []


    def deposit(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Amount should be greater than zero")

            self.balance += amount
            self.transactions.append(f"Deposited: {amount}")
            print("Money deposited successfully")

        except ValueError as e:
            print(e)


    def withdraw(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Amount should be greater than zero")

            if amount > self.balance:
                raise ValueError("Insufficient balance")

            self.balance -= amount
            self.transactions.append(f"Withdrawn: {amount}")
            print("Money withdrawn successfully")

        except ValueError as e:
            print(e)


    def display(self):
        print("\n--- Account Details ---")
        print("Account Number:", self.account_number)
        print("Name:", self.name)
        print("Balance:", self.balance)


    def show_transactions(self):
        print("\n--- Transaction History ---")

        if len(self.transactions) == 0:
            print("No transactions found")
        else:
            for transaction in self.transactions:
                print(transaction)