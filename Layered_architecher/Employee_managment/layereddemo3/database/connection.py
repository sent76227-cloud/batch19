import mysql.connector
class Database:
    def connect(self):
        connection=mysql.connector.connect(
            host="localhost",user="root",password="Tarunsen@2005",database="batch19_123")
        return connection