class BankAccount:
    
    def __init__(self, account_number, balance):
        self.__account_number = account_number  # Private attribute
        self.__balance = balance               # Private attribute

    # Getter for balance
    def get_balance(self):
        return self.__balance

    # Setter for account number
    def set_account_number(self, number):
        self.__account_number = number

    # Deposit method
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New Balance: {self.__balance}")
        else:
            print("Invalid deposit amount!")

    # Withdraw method
    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.__balance:
                self.__balance -= amount
                print(f"Withdrew {amount}. Remaining Balance: {self.__balance}")
            else:
                print("Insufficient balance!")
        else:
            print("Invalid withdraw amount!")

    # Display account info
    def display_account(self):
        print(f"Account Number: {self.__account_number}")
        print(f"Balance: {self.__balance}")


# ====== Demo ======
account1 = BankAccount(101, 5000)

# Access via methods
account1.display_account()
account1.deposit(2000)
account1.withdraw(1500)
print("Current Balance via Getter:", account1.get_balance())

# Update account number via setter
account1.set_account_number(202)
account1.display_account()

# Attempt direct access (will fail)
# print(account1.__balance)  # Uncommenting will raise AttributeError
