import mysql.connector as db;

conn = db.connect(host="localhost",user="root",password="Tarunsen@2005")
c = conn.cursor()
c.execute("show databases")
for i in c:
    print(i)