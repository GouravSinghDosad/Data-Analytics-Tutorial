import sys
from database_1 import DBhelper

class Flipkart:

    def __init__(self):

        # Connecting to the databse first
        self.db = DBhelper()
        self.menu()

    def menu(self):

        user_input = input("""
        1. Enter 1 to Register
        2. Enter 2 to Login
        3. Anything else to leave
        """)

        if user_input == "1":
            self.register()
        elif user_input == "2":
            self.login()
        else:
            sys.exit(1000)


    def register(self):
        name = input("Enter your name: ")
        email = input("Enter your Email: ")
        password = input("Enter your password: ")

        response = self.db.register(name, password, email)

        if response:
            print("Registration Succesful")
        else:
            print("Registration Failed")

        self.menu()

    def login(self):

        password = input("Enter the user's Password: ")
        email = input("Enter the user's Email: ")
        data = self.db.search(password, email)

        if len(data) == 0:
            print("Incorrect email/password")
            self.login()
        else:
            print("Hi, ", data[0][0])


    #
obj = Flipkart()
