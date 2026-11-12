class Bank_Account():
    def __init__(self, name, balance): 
        self.name = name
        self.balance = balance

    def deposit(self):
        amount_added = int(input(f"Enter the amount to be deposited "))
        self.balance = self.balance + amount_added
        print(f"Amount Deposited. Your current balance is {self.balance} ")

    def withdraw(self, amount_withdrawn):
        self.balance = self.balance - amount_withdrawn
        print(f"Amount has been withdrawn. Your current balance is {self.balance}")

    def check_balance(self):
        print(f"Your current balance is {self.balance}")

    def display(self):
        print(self.name, self.balance)



p = Bank_Account("Daniel", 100)
p.deposit()
print(p.balance)

p.withdraw(40)
7

p.check_balance()

p.display()




    
      
       
       
       
       

           