import random
def login(func):
    def wrapper(self, *args, **kwargs):
        try:
            num = int(input("Enter your Account Number: "))
            word = input("Enter the Password: ")
            if len(word) == 0 and word.strip() == "":
                return "Please enter the password"
            if num == self.Acc_num and word == self.password:
                return func(self, *args, **kwargs)
            return "Incorrect Credentials"
        except ValueError:
            return "Account number must be numeric"
    return wrapper
class Account:
        def __init__(self, name, age, amount): 
            self.name = name 
            self.age = age 
            self.amount = amount 
            self.Acc_num = random.randint(1000000, 9999999) 
            self.password = input("Enter the password: ")
            self.history = [] 
        def wish(self): 
            return f"Hello, {self.name} \nYour Account is created and your account number is {self.Acc_num}"
        def record(self): 
            file = open("Account.txt", "w") 
            file.write(f"Acc_holder name: {self.name}\n") 
            file.write(f"Age: {self.age}\n") 
            file.write(f"Account Number: {self.Acc_num}\n") 
            file.write(f"Account Balance: {self.amount}\n") 
            file.close()
        @login
        def account_balance(self):
             return f"Your Account Balance is {self.amount}"
        @login
        def deposit(self):
            try:
                amount = int(input("Enter the amount: "))
                if(amount < 0):
                    return "Enter Valid Input"
            except ValueError:
                return "Amount should be integer"
            self.amount += amount
            self.record()
            self.history += [f"Deposited - {amount}"]
            return f"Your Current Balance is {self.amount}"
        @login
        def withdraw(self):
            try:
                Balance = int(input("Enter the amount: "))
                if(Balance < 0):
                    return "Enter valid input"
            except ValueError:
                return "Amount should be integer"
            if(self.amount >= Balance):
                self.amount -= Balance
                self.record()+= [f"Withdrawn - {Balance}"]
                return f"Withdraw Successful. Your Current Balance is {self.amount}"    
            return "Insufficient Balance"
        @login
        def change_pin(self):
            new_password = input("Enter the new password: ")
            if len(new_password) == 0 or new_password.strip() == "":
                return "Password can't be empty"
            self.password = new_password
            self.history.append("Pin changed Successfully")
            return "Pin changed successfully"
    
        def transaction_history(self):
            if(len(self.history) == 0):
                return "No transaction found"
            file = open("transactions.txt", "a")
            for transaction in self.history:
                file.write(transaction + '\n')
            file.close()
        

obj = Account("Vikyath", 19, 10000)
print("0.Create")
print("1.Check balance")
print("2.Deposit")
print("3.Withdraw")
print("4.Change pin")
print("5.Transaction History")
print("6.Exit")

while True:
    choice = input("Enter a number: ")
    if choice == "0":
        print(obj.wish())
        obj.record()
    elif choice == '1':
        print(obj.account_balance())
    elif choice == '2':
        print(obj.deposit())
    elif choice == '3':
        print(obj.withdraw())
    elif choice == '4':
        print(obj.change_pin())
    elif choice == '5':
        obj.transaction_history()
        file = open("transactions.txt", "r")
        print(file.read())
    elif choice == '6':
        print("Thank you for using all services")
        break
    else:
        print("Thank you")