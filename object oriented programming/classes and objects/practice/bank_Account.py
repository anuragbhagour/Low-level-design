#Problem: Create a BankAccount class that manages a simple bank account 
# with deposit, withdrawal, and balance checking functionality.

#solution: class
class bank_account:
    #contructor
    def __init__(self, accountnumber, ownername , balance):
        self.accountnumber = accountnumber
        self.ownername = ownername 
        self.balance = 0
    
    def deposite(self, amount):
        self.balance += amount
    
    def withdraw(self, amount):
        self.balance -= amount
        
    def get_balance(self):
        print(f"{self.accountnumber} has {self.balance} ruppy")
        
account1 = bank_account("01202", "anurag", 0)
account1.deposite(1000)
account1.get_balance()
        
    
    