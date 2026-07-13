import json
from account import Account


class Bank:

    def __init__(self):
        self.accounts = {}
        self.load_accounts()


    def create_account(self, account_number, name, balance):
        print("Current accounts:", self.accounts)
        if account_number in self.accounts:
            print("Account already exists")
            return

        account = Account(account_number, name, balance)
        self.accounts[account_number] = account
        self.save_accounts()
        print("Account created successfully")


    def get_account(self, account_number):
        if account_number in self.accounts:
            return self.accounts[account_number]
        else:
            print("Account not found")
            return None


    def save_accounts(self):
        data = {}

        for acc_no, account in self.accounts.items():
            data[acc_no] = {
                "name": account.name,
                "balance": account.balance,
                "transactions": account.transactions
            }

        with open("accounts.json", "w") as file:
            json.dump(data, file, indent=4)


    def load_accounts(self):
        try:
            with open("accounts.json", "r") as file:
                data = json.load(file)

                for acc_no, details in data.items():
                    account = Account(
                        int(acc_no),
                        details["name"],
                        details["balance"]
                    )

                    account.transactions = details.get("transactions", [])

                    self.accounts[int(acc_no)] = account
                    print("Loaded accounts:", self.accounts)

        except (FileNotFoundError, json.JSONDecodeError):
            pass