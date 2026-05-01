class ATM:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance
        
    def deposit(self,amount):
        if amount>0:
            self.__balance=self.__balance+amount
        else:
            print("invalid amount.")
        
    def withdraw(self,amount):
        if amount >0 and self.__balance>=amount:
            self.__balance=self.__balance-amount
        else:
            print("insufficient Balance!!")
            
    def get_balance(self):
        return self.__balance
        
    def display(self):
        print(self.name)
        print("balance is",self.__balance)
        
A1 = ATM("disha",100000)
A1.deposit(0)
A1.display()
