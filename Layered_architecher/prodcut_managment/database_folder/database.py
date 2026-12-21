import mysql.connector

class database_class:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "Tarunsen@2005",
            database = "stu_managment_layer"
            )
        