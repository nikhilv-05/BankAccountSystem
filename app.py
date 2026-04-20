class BankAccount:
    def __init__(self, account_holder, balance=1000):
        self.account_holder = account_holder
        self.__balance = balance   # encapsulation (private)

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"{amount} deposited successfully")
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"{amount} withdrawn successfully")
        else:
            print("Insufficient balance")

    def check_balance(self):
        print(f"Current balance: {self.__balance}")


# Usage
name = input("Enter account holder's name: ")
deposit_amount = float(input("Enter initial deposit amount: "))
withdraw_amount = float(input("Enter withdrawal amount: "))

acc1 = BankAccount(name)

acc1.deposit(deposit_amount)
acc1.withdraw(withdraw_amount)
acc1.check_balance()