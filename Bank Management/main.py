import json

import random
import string
from pathlib import Path


class Bank:
    database='data.json'
    data=[]
    try:
        if Path(database).exists():
            with open(database) as file:
                data=json.load(file)
    except Exception as e:
        print(e)
    @staticmethod
    def update():
        with open(Bank.database,'w') as fs:
            fs.write(json.dumps(Bank.data))
    
    @classmethod
    def __accountGenerator(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits,k=3)
        spchar = random.choices("!@#$%^&*",k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)
    
    
    def createAccount(self):
        info={
            "name": input("enter your name  "),
            "age": int(input("enter your age  ")),
            "email": input("enter your email  "),
            "pin": input("enter your 4 number pin  "),
            "account_number": Bank.__accountGenerator(),
            "balance": 0
        }
        if info['age']<18 or len(str(info["pin"]))!=4:
            print("invalid details")
        else:
            print("account created successfully")
            for i in info:
                print(f"{i} : {info[i]}")
            print(f'your account number is {info["account_number"]}, please remember it for future use')
            
            Bank.data.append(info)

            Bank.update()


    def deposit(self):
        accountNumber = input("enter your account number  ")
        pin = input("enter your pin  ")

        userdata = [i  for i in Bank.data if i['account_number']== accountNumber and i['pin']==pin]

        if userdata == False:
            print("invalid account number or pin")
        else:
            amount = int(input("enter the amount you want to deposit :"))
            if amount<=0:
                print("invalid amount")
            else:
                userdata[0]['balance'] += amount
                Bank.update()
                print(f"you have successfully deposited {amount} to your account, your current balance is {userdata[0]['balance']}")


    def withdraw(self):
        accountNumber = input("enter your account number  ")
        pin = input("enter your pin  ")

        userdata = [i  for i in Bank.data if i['account_number']== accountNumber and i['pin']==pin]

        if userdata == False:
            print("invalid account number or pin")
        else:
            amount = int(input("enter the amount you want to withdraw :"))
            if amount<=0 or amount>userdata[0]['balance']:
                print("invalid amount")
            else:
                userdata[0]['balance'] -= amount
                Bank.update()
                print(f"you have successfully withdrawn {amount} from your account, your current balance is {userdata[0]['balance']}")

    def checkBalance(self):
        accountNumber = input("enter your account number  ")
        pin = input("enter your pin  ")

        userdata = [i  for i in Bank.data if i['account_number']== accountNumber and i['pin']==pin]

        if userdata == False:
            print("invalid account number or pin")
        else:
            print(f"your current balance is {userdata[0]['balance']}")


    def updateDetails(self):
            accountNumber = input("enter your account number  ")
            pin = input("enter your pin  ")

            userdata = [i  for i in Bank.data if i['account_number']== accountNumber and i['pin']==pin]

            if userdata == False:
                print("invalid account number or pin")
            else:
                name = input("enter your new name  ")
                email = input("enter your new email  ")
                if name:
                    userdata[0]['name'] = name
                if email:
                    userdata[0]['email'] = email
                Bank.update()
                print("your details have been updated successfully")   
    def closeAccount(self):
        accountNumber = input("enter your account number  ")
        pin = input("enter your pin  ")

        userdata = [i  for i in Bank.data if i['account_number']== accountNumber and i['pin']==pin]

        if userdata == False:
            print("invalid account number or pin")
        else:
            Bank.data.remove(userdata[0])
            Bank.update()
            print("your account has been closed successfully") 
    

user=Bank()
while True:
    print("welcome to the bank")
    print("press 1 for creating an account")
    print("press 2 for depositing money")
    print("press 3 for withdrawing money")
    print("press 4 for checking balance")
    print("press 5 for updating account details")
    print("press 6 for closing account")
    print("press 7 for exit")

    check = int(input("enter your choice  "))
    if check == 1:
        user.createAccount()
    elif check == 2:
        user.deposit()
    elif check == 3:
        user.withdraw() 
    elif check == 4:
        user.checkBalance() 
    elif check == 5:
        user.updateDetails()
    elif check == 6:
        user.closeAccount() 
    elif check == 7:
        print("thank you for using our services")
        break