# Name=input("enter your name:")
# pin=int(input("enter your pin:"))
#
#
# class Bankaccount:
#  def __init__(self, balance):
#      self.balance=balance
#  def deposit(self,amount):
#       self.balance+=amount
#  def withdraw(self,amount):
#      self.balance-=amount
#  def display_balance(self):
#      return self.balance
#
# obj=Bankaccount(50000)
# obj.deposit(1000)
# print("you have been credited 1000 rupee")
# obj.withdraw(1110)
# print("withdrawn 1110 from nic bank where rs" ,"10 is the service charge")
# obj.display_balance()
# print("your current balance is ",obj.display_balance())

# bank account open (requirement for bank account inside a class)
# bank accounts append
# filter bank accounts by account holder name
# # let user delete bank account
# # zero balance report
# # information system
# class  CreatingAccount:
#     # global citizen_number
#     # global First_name
#     # global Last_name
#     # global age
#     # global address
#
#     # def __init__(self, citizen_number, first_name, last_name, age, address):
#     #     self.first_name = input("enter your first name: ")
#     #     self.last_name = input("enter your last name: ")
#     #     self.age = int(input("enter your age: "))
#     #     self.address = input("enter your address: ")
#     #     self.citizen_number = int(input("enter your citizen number: "))
#
#
#     def __init__(self,first_name,last_name,age,address,citizen_number,pin):
#         self.first_name = first_name
#         self.last_name = last_name
#         self.age = age
#         self.address = address
#         self.citizen_number = citizen_number
#         self.pin = pin
#
# class Transaction:
#      def __init__(self, balance=0):
#       self.balance=balance
#      def deposit(self,amount):
#         self.balance+=amount
#      def withdraw(self,amount):
#          if self.balance == 0:
#              print("you dont have balance to withdraw")
#          elif self.balance<amount:
#              print("you are gareeb paisa thorai cha","you dont have enough balance to withdraw")
#
#          else:
#              self.balance-=amount
#              print("you have withdrawn :",amount)
#      def display(self):
#           print("Name:", self.first_name, self.last_name)
#           print("Balance:", self.balance)
#
#
# accounts=[]
# citizen_number = int(input("Enter citizen_number: "))
# first_name = input("Enter first name: ")
# last_name = input("Enter last name: ")
# age = int(input("Enter age: "))
# address = input("Enter address: ")
# pin = int(input("Set PIN: "))
#
# user = CreatingAccount(first_name,last_name,age,address,citizen_number,pin)
# accounts.append(user)
#
# print("Account created successfully!")
#
# class login:
#
#
#        while True:
#            print("n1.Deposit  2.Withdraw  3.Check Balance  4.Exit")
#            choice= int(input("Enter choice: "))
#
#            if choice == 1:
#                amt = int(input("Amount: "))
#                  current_user.deposit(amt)
#
#                elif choice == 2:
#                     amt = int(input("Amount: "))
#                      current_user.withdraw(amt)
#
#               elif choice == 3:
#                   current_user.display()
#
#             elif choice == 4:break
