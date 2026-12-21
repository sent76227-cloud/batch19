from service.student_service import student_servic
from model.student_model import Student


print("Wellcome to student world !")
service  = student_servic()
while True:
    print("1.Insert studnet: ")
    print("2.Gell all student : ")
    print("3. delete by name ")
    print("4.Update ")

    choice = int(input("enter your choice: "))
    match (choice):
        case 1:
            roll_no = int(input("enter roll number: "))
            name = input("enter name: ")
            age = int(input("enter age: "))
            marks = int(input("enter marks"))
            student = Student(roll_no,name,age,marks) 
            service.insert_student(student)
        case 2 :
            service.displaystudent()
        case 3:
            name = input("enter name: ")
            service.deletestudent_service(name)
        case 4:
            emp_id = int(input("enter emp id: "))
            name = input("enter emp name :b")
            age = int(input("enter age: "))
            marks = int(input("Enter marks: "))
            service.updatedstudent_service(emp_id,name, age,marks)