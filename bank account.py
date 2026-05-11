class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def deposite(self,amount):
        self.balance+=amount
        print("Deposited:",amount)
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print("withdrawn:",amount)
        else:
            print("insufficient balance")
    def display(self):
        print(self.name,"Balance:",self.balance)
acc1=BankAccount("haarika",1000)
acc1.deposite(500)
acc1.withdraw(300)
acc1.display()
