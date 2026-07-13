from bank import Bank

bank = Bank()

while True:
    print("\n--- Bank Management System ---")
    print("1. Create Account")
    print("2. Check Account")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Transaction History")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        try:
            acc_no = int(input("Enter account number: "))

            if acc_no in bank.accounts:
                print("Account already exists")
            else:
                name = input("Enter name: ")
                balance = int(input("Enter initial balance: "))

                bank.create_account(acc_no, name, balance)

        except ValueError:
            print("Please enter numbers only")


    elif choice == "2":
        try:
            acc_no = int(input("Enter account number: "))

            account = bank.get_account(acc_no)

            if account:
                account.display()

        except ValueError:
            print("Please enter numbers only")


    elif choice == "3":
        try:
            acc_no = int(input("Enter account number: "))
            amount = int(input("Enter deposit amount: "))

            account = bank.get_account(acc_no)

            if account:
                account.deposit(amount)
                bank.save_accounts()

        except ValueError:
            print("Please enter numbers only")


    elif choice == "4":
        try:
            acc_no = int(input("Enter account number: "))
            amount = int(input("Enter withdraw amount: "))

            account = bank.get_account(acc_no)

            if account:
                account.withdraw(amount)
                bank.save_accounts()

        except ValueError:
            print("Please enter numbers only")


    elif choice == "5":
        try:
            acc_no = int(input("Enter account number: "))

            account = bank.get_account(acc_no)

            if account:
                account.show_transactions()

        except ValueError:
            print("Please enter numbers only")


    elif choice == "6":
        print("Thank you for using Bank System")
        break


    else:
        print("Invalid choice")