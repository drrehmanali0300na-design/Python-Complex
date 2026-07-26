# Bank Management System


# =========================
# CLASS
# =========================

class BankAccount:                                      # Class

    def __init__(self, name, account_number, pin, balance):   # Constructor

        self.name = name                                # Name store
        self.account_number = account_number            # Account number store

        self.__pin = pin                                # Private PIN - Encapsulation
        self.__balance = balance                        # Private Balance - Encapsulation

        self.transactions = []                          # Transaction History List


    # =========================
    # DEPOSIT METHOD
    # =========================

    def deposit(self, amount):                          # Deposit Method

        if amount > 0:                                  # Amount check

            self.__balance = self.__balance + amount    # Balance mein amount add

            self.transactions.append(                  # Transaction save
                "Deposit: $" + str(amount)
            )

            print("\nDeposit Successful!")              # Success message
            print("New Balance: $", self.__balance)     # New balance


        else:

            print("\nInvalid Amount!")                  # Invalid amount


    # =========================
    # WITHDRAW METHOD
    # =========================

    def withdraw(self, amount, pin):                    # Withdraw Method

        if pin != self.__pin:                           # PIN check

            print("\nWrong PIN!")                       # Wrong PIN message
            return                                      # Method stop


        if amount <= self.__balance:                    # Balance check

            self.__balance = self.__balance - amount    # Balance se amount minus

            self.transactions.append(                  # Transaction save
                "Withdrawal: $" + str(amount)
            )

            print("\nWithdrawal Successful!")           # Success message
            print("Remaining Balance: $", self.__balance)


        else:

            print("\nInsufficient Balance!")             # Balance kam hai


    # =========================
    # SHOW ACCOUNT METHOD
    # =========================

    def show_account(self):                             # Account Details Method

        print("\n----- Account Details -----")

        print("Name:", self.name)                       # Name show
        print("Account Number:", self.account_number)   # Account number show
        print("Balance: $", self.__balance)             # Balance show


    # =========================
    # ACCOUNT TYPE METHOD
    # =========================

    def show_account_type(self):                        # Account Type Method

        print("General Bank Account")                   # Default account type


    # =========================
    # TRANSACTION HISTORY
    # =========================

    def show_transactions(self):                        # Transaction History Method

        print("\n========== TRANSACTION HISTORY ==========")

        if len(self.transactions) == 0:                 # Check history empty hai?

            print("No transactions found.")             # No transaction


        else:

            for transaction in self.transactions:       # History mein loop

                print("-", transaction)                 # Har transaction show


# ==================================================
# INHERITANCE
# ==================================================


class SavingsAccount(BankAccount):                      # Inheritance

    def show_account_type(self):                        # Polymorphism

        print("Account Type: Savings Account")


class CurrentAccount(BankAccount):                      # Inheritance

    def show_account_type(self):                        # Polymorphism

        print("Account Type: Current Account")


# ==================================================
# MULTIPLE ACCOUNTS
# ==================================================

accounts = []                                           # Multiple accounts ki list


# ==================================================
# FIND ACCOUNT FUNCTION
# ==================================================

def find_account(account_number):                       # Account Search Function

    for account in accounts:                            # Har account check

        if account.account_number == account_number:    # Account number match

            return account                              # Account return


    return None                                         # Account nahi mila


# ==================================================
# MAIN MENU
# ==================================================

while True:                                             # Menu continuously chalega

    print("\n========== BANK MANAGEMENT SYSTEM ==========")

    print("1. Create Account")                          # Create account
    print("2. Show Account")                            # Show account
    print("3. Deposit Money")                           # Deposit
    print("4. Withdraw Money")                          # Withdraw
    print("5. Account Type")                            # Account type
    print("6. Search Account")                          # Search account
    print("7. Transaction History")                     # History
    print("8. Exit")                                    # Exit

    choice = input("\nEnter Your Choice: ")             # User choice


    # ==================================================
    # CREATE ACCOUNT
    # ==================================================

    if choice == "1":                                  # Choice 1

        print("\n========== CREATE ACCOUNT ==========")

        name = input("Enter Name: ")                    # User name
        account_number = input("Enter Account Number: ") # Account number
        pin = input("Create PIN: ")                     # PIN


        print("\nSelect Account Type:")

        print("1. Savings Account")                     # Savings option
        print("2. Current Account")                     # Current option

        account_type = input("Enter Choice: ")          # Account type choice

        balance = float(                               # Initial balance
            input("Enter Initial Balance: $")
        )


        # Check Duplicate Account

        existing_account = find_account(account_number) # Account search

        if existing_account is not None:                # Agar account already exist karta hai

            print("\nAccount Number Already Exists!")


        else:

            if account_type == "1":                     # Savings Account

                account = SavingsAccount(               # Object Creation
                    name,
                    account_number,
                    pin,
                    balance
                )

                accounts.append(account)                # Object list mein add

                print("\nSavings Account Created Successfully!")


            elif account_type == "2":                   # Current Account

                account = CurrentAccount(               # Object Creation
                    name,
                    account_number,
                    pin,
                    balance
                )

                accounts.append(account)                # Object list mein add

                print("\nCurrent Account Created Successfully!")


            else:

                print("\nInvalid Account Type!")        # Wrong choice


    # ==================================================
    # SHOW ACCOUNT
    # ==================================================

    elif choice == "2":                                 # Choice 2

        account_number = input(                         # Account number
            "Enter Account Number: "
        )

        account = find_account(account_number)          # Account search

        if account is not None:                         # Account found

            account.show_account()                      # Account details show

        else:

            print("\nAccount Not Found!")               # Account not found


    # ==================================================
    # DEPOSIT
    # ==================================================

    elif choice == "3":                                 # Choice 3

        account_number = input(                         # Account number
            "Enter Account Number: "
        )

        account = find_account(account_number)          # Account search

        if account is not None:                         # Account found

            amount = float(                             # Deposit amount
                input("Enter Deposit Amount: $")
            )

            account.deposit(amount)                     # Deposit method call

        else:

            print("\nAccount Not Found!")               # Account not found


    # ==================================================
    # WITHDRAW
    # ==================================================

    elif choice == "4":                                 # Choice 4

        account_number = input(                         # Account number
            "Enter Account Number: "
        )

        account = find_account(account_number)          # Account search

        if account is not None:                         # Account found

            amount = float(                             # Withdraw amount
                input("Enter Withdraw Amount: $")
            )

            pin = input("Enter PIN: ")                  # PIN input

            account.withdraw(amount, pin)               # Withdraw method call

        else:

            print("\nAccount Not Found!")               # Account not found


    # ==================================================
    # POLYMORPHISM
    # ==================================================

    elif choice == "5":                                 # Choice 5

        account_number = input(                         # Account number
            "Enter Account Number: "
        )

        account = find_account(account_number)          # Account search

        if account is not None:                         # Account found

            account.show_account_type()                 # Polymorphism

        else:

            print("\nAccount Not Found!")               # Account not found


    # ==================================================
    # SEARCH ACCOUNT
    # ==================================================

    elif choice == "6":                                 # Choice 6

        account_number = input(                         # Account number
            "Enter Account Number: "
        )

        account = find_account(account_number)          # Search account

        if account is not None:                         # Account found

            print("\nAccount Found!")

            account.show_account()                      # Details show

        else:

            print("\nAccount Not Found!")               # Account not found


    # ==================================================
    # TRANSACTION HISTORY
    # ==================================================

    elif choice == "7":                                 # Choice 7

        account_number = input(                         # Account number
            "Enter Account Number: "
        )

        account = find_account(account_number)          # Account search

        if account is not None:                         # Account found

            account.show_transactions()                 # History show

        else:

            print("\nAccount Not Found!")               # Account not found


    # ==================================================
    # EXIT
    # ==================================================

    elif choice == "8":                                 # Choice 8

        print("\nThank you for using our Bank System!")

        break                                           # While loop stop


    else:

        print("\nInvalid Choice!")                      # Wrong menu choice