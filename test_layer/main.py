from model.model_file import model_class
from service.service import service_class

service_obj = service_class()
while True:
    print("1 Add employee ")
    print("2 Update employee: ")
    print("3 display all employee")
    print("4 Department-wise employee")
    print("5  salary increment")
    print("6 Display higesh paid" )
    print("7 dispaly employees above avg " )
    print(" 8 existt")
    choice = int(input("enter choice: "))
    match choice:
        case 1:
           id = int(input("Enter employee id: "))
           name = input("Enter employee name: ")
           dept = input("Enter department name")
           salary = float(input("Enter salary: "))
           exp = int(input("enter experience: "))
           employee =  model_class(id,name,dept,salary,exp)
           service_obj.add_employee(employee)

        case 2:
            id = int(input("Enter id: "))
            new_name = input("Enter new name: ")
            new_salary = float(input("Enter new salary : "))
            service_obj.update_employee(id,new_name,new_salary)

        case 3:
            service_obj.show_emp()


        case 4:
            dept = input("Enter Department Name: ")
            data, stats = service_obj.department_report(dept)
        
            if data:
                print("\nEmployees in", dept, "Department")
                for row in data:
                    print(row.id, "|", row.name, "|", row.salary, "|", row.exp)
        
                print("Total Employees:", stats[0])
                print("Average Salary:", round(stats[1], 2))
            else:
                print("No employees found in this department!")
        
        case 6:
            result = service_obj.highest_salary()
            if result:
                print("\nHighest Paid Employee Details")
                for row in result:
                    print("Employee ID:", row.id)
                    print("Employee Name:", row.name)
                    print("Department:", row.department)
                    print("Salary:", row.salary)
                    print("Experience:", row.exp, "Years")
            else:
                print("No employees found!")
        case 7:
            result = service_obj.above_average_salary()
            if result:
                print("\nEmployees Having Salary Above Average")
                for row in result:
                    print(row.id, "|", row.name, "|", row.department, "|", row.salary, "|", row.exp)
            else:
                print("No employees found!")
        case 8:
            print("Thank you for using Employee Payroll Management System!")
            break
            
        
            