"""
TASK: Create a BankAccount class.

Requirements:
1. Each account should have an owner name and a starting balance.
2. Provide a method to deposit money.
3. Provide a method to withdraw money (only if sufficient balance).
4. Provide a method to check current balance.

Example Usage:
    acc = BankAccount("Alice", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc.get_balance())  # 1300
"""
class BankAccount:
    def __init__(self,name,balance=0):
        self.name = name
        self.balance = balance

    def Deposit(self,amount):
        return amount + self.balance
    
    def Withdraw(self,amount):
        return self.balance - amount
    
    def get_balance(self):
        return self.balance

acc = BankAccount("Alice",1000)
acc.Deposit(500)
acc.Withdraw(200)
print(acc.get_balance())

    
    