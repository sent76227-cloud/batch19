from dao.studentdao import student_dao
class student_servic:
    def insert_student(self,student):
        if student.age < 0 or student.age > 100:
            print("Studnet age should be greater then zero or less then 100  ")
            return
        if student.marks > 100:
            print("marks must be less then 100")
            return
        print("servicde :processing employee")
        doa = student_dao()
        doa.add_student(student)

    def displaystudent(self):
        doa = student_dao()
        student = doa.getstudent()
        if len(student) == 0:
            print("No student found")
            return
        for row in student:
            print(row.roll_no,row.name,row.age ,row.marks)
    def deletestudent_service(self,name):
        doa = student_dao()
        affectedrows = doa.deletebyname(name)
        if affectedrows > 0 :
            print("Employee deleted successfully ")
        else:
            print("employee not found : ")

    def updatedstudent_service(self,roll_no,name,age,marks):
        doa = student_dao()
        affected = doa.updatestudent(roll_no,name,age,marks)
        if affected > 0:
            print("data updated successfully: ")
        else:
            print("Invalide Enter")
            
            
        