from dao.employeedao import EmployeeDao
class EmployeeService:
    def addemployee(self,employee):
        if employee.id<=0:
            print("Id must be positive")
            return
        if employee.name.strip()=="":
            print("Name can not be empty")
            return
        print("Service: Processing employee")
        dao = EmployeeDao()
        dao.saveemployee(employee)


        

    def displayallemployees(self):
        dao = EmployeeDao()
        employees = dao.getallemployees()
        if len(employees)==0:
            print("NO employee Found")
            return
        for employee in employees:
            print("ID: ",employee.id)
            print("name: ",employee.name)
            print("salary: ",employee.salary)

    def search_employee(self,eid):
        dao = EmployeeDao()
        employee = dao.getemployeebyid(eid)
        if employee is None:
            print("employee not found")
        else:
            print("ID: ",employee.id)
            print("name: ",employee.name)
            print("salary: ",employee.salary)
    def modify_employee(self,employee):
        dao = EmployeeDao()
        if employee.name.strip() == "":
            print("employee name cant be empty: ")
            return
        affectedrows = dao.update_employee(employee)
        if affectedrows > 0:
            print("employee updated successfully")
        else:
            print("employee not found: ")
       

    def remove_employee(self,eid):
        dao = EmployeeDao()
        affectedrows  = dao.delete_employee(eid)
        if affectedrows > 0:
            print("employee deleted successfully")
        else:
            print("employee not found ")