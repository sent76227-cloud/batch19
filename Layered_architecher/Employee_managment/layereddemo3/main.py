from service.employeeservice import EmployeeService
from model.Employee import Employee

print("welcome to our software")

service=EmployeeService()
while True:
  print("1.Add employee")
  print("2.Display all employees")
  print("3.Search employee by ID")
  print("4.Update employee ")
  print("5. Delete employee ")
  print("6.Exit")
  choice = int(input("Enter your choice: "))

  if choice==1:
    eid = int(input("Enter id : "))
    name = input("Enter name: ")
    salary = float(input("Enter salary: "))
    employee=Employee(eid,name,salary)
    service.addemployee(employee)

  elif choice==2:
    service.displayallemployees()

  elif choice==3:
    eid = int(input("Enter employee ID to search: "))
    service.search_employee(eid)

  elif choice==4:
    eid = int(input("enter_id "))
    name = input("Enter name: ")
    salary = float(input("enter salary"))
    employee = Employee(eid,name,salary)
    service.modify_employee(employee)
  elif choice == 5:
    eid = int(input("Enter id to delete: "))
    service.remove_employee(eid)
  elif choice==6:
    print("Application closed")
    break

  else:
    print("Invalid choice!")
