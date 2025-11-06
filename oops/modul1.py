'''
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance   # private

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance

acc = BankAccount(1000)
acc.deposit(500)
print(acc.get_balance())  # 1500 


class computer:
    def config(self):
        print("i5, 16gb, 2TB")

com1 = computer()
com2 = computer()
computer.config(com1) 

com1.config()
com2.config() '''

 
class bankAccount:
    def __init__(self, name, account_no, ifsc_code, balance=0):
        self.name = name
        self.account_no = account_no
        self.ifsc_code = ifsc_code
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return f"Deposit ${amount}. New balance: ${self.balance}"
        else:
            return "Invalid amount deposited."

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            return f"Withdraw ${amount}. New balance: ${self.balance}"
        else:
            return "Insufficient funds or invalid withdrawal amount."

    def balance_enquiry(self):
        return f"Account holder: {self.name}\nAccount No: {self.account_no}\nIFSC Code: {self.ifsc_code}\nBalance: ${self.balance}"

bank = bankAccount("narendra", "7672028447", "tgbs090908", 100)
print(bank.balance_enquiry())
print(bank.deposit(500))
print(bank.withdraw(200))
print(bank.balance_enquiry())
print(bank.withdraw(200))