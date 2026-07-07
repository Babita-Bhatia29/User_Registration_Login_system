import sys
from dbhelper import DBhelper
class Flipkart:
    def __init__(self):

        #connect to database
        self.db=DBhelper()
        self.menu()
    def menu(self):


        user_input=input("""
        1. Enter 1 to register
        2. Enter 2 to login
        3.Anything else to leave
        """)
        if user_input=="1":
            self.register()
        elif user_input=="2":
            self.login()
        else:
            sys.exit(1000)

    def login_menu(self):
        input("""1.Enter 1 to see Profile
        2.Enter 2 to edit profile
        3. Enter 3 to delete profile
        4.Enter 4 to logout""")
    def register(self):
        name=input("enter your name")
        email=input("enter your email")
        password=input("enter your password")

        response =  self.db.register(name,email,password)
        if response==1:
            print("Registration Successful")
            self.menu()
        else:
            print("Registration Failed")
        self.menu()

    def login(self):
        email = input("enter your email")
        password = input("enter your password")


        data = self.db.search(email,password)
        if len(data) == 0:
            print("Incorrect Email/password")
            self.login()
        else:
            print("Hello",data[0][1])
            self.login_menu()



obj=Flipkart()