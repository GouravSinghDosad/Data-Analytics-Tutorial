import sys

import mysql.connector

class DBhelper:

    def __init__(self):

        try:
            # This function in return gives us a connection object which we store in a variable, we did this because to kinda talk with database everytime we need to login so we stored this data to use again and again

            self.conn = mysql.connector.connect(host="localhost", username="root", password="", database="sql notes db")

            # Now we need a cursor object, this object have the capability to talk to with database

            self.mycursor = self.conn.cursor()
        except:
            print("Some error occured while connecting to the database")
            sys.exit(0)

        else:
            print("Connected to the Databse")


    def register(self, name, password, email):

        try:
            # This execute function will run the querry mentioned inside it and it will perform that task and add the data in Database

            query = """INSERT INTO `users`('name', 'id', 'passeord', 'email') VALUES ('{}', NULL, '{}', '{}');"""
            self.mycursor.execute(query.format(name, password, email))
            self.conn.commit()

            # See that ".format(name, email, password)", it will put the values directly from users input

        except:
            return -1
        else:
            return 1

    def search(self, password, email):

        query = """SELECT * FROM users WHERE password LIKE '{}' AND email LIKE '{}'"""

        # Here mycursor will store the data that we get after executing the "query"
        # Here what we did is only for read
        self.mycursor.execute(query.format(password, email))

        # Here we are fetching and storing the data from mycursor
        data = self.mycursor.fetchall()

        return data




