import mysql.connector


class database_class:
    def connect(self):
        connection = mysql.connector.connect(host='localhost', user='root', password='Tarunsen@2005', database='student_layer')
        
        return  connection
    