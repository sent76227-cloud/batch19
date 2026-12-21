from database.database import database_class
from model.student_model import Student
class student_dao:
    def add_student(self,student):
        print("Dao: saving employee")
        db = database_class()
        connection = db.connect()
        cursor  = connection.cursor()
        query  = "insert ignore into student(roll_no,name,age,marks) values (%s,%s,%s,%s)"
        values = (student.roll_no,student.name,student.age,student.marks)
        cursor.execute(query,values)
        connection.close()
        cursor.close()
        print("Student saved successfully: ")

    def getstudent(self):
        db = database_class()
        connection = db.connect()
        cursor  = connection.cursor()
        query = "select * from student"      
        cursor.execute(query)
        result = cursor.fetchall()
        stu = []
        for i in result:
            stunt = Student(i[0],i[1],i[2],i[3])
            stu.append(stunt)
        cursor.close()
        connection.close()
        return stu
    def deletebyname(self,name):
        db = database_class()
        connection = db.connect()
        cursor  = connection.cursor()      
        query = ("delete from student where name = %s")
        cursor.execute(query,(name,))
        connection.commit()
        affacted = cursor.rowcount
        cursor.close()
        connection.close()
        return affacted
    def updatestudent(self,roll_no,name,age,marks):
        db = database_class()
        connection = db.connect()
        cursor  = connection.cursor() 

        query = ("update student set name = %s,age = %s,marks = %s where roll_no = %s")
        values = [name,age,marks,roll_no]
        cursor.execute(query,values)
        connection.commit()
        affectedrows = cursor.rowcount
        cursor.close()
        connection.close()
        return affectedrows
        