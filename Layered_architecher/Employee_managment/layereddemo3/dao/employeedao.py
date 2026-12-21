from database.connection import Database
from model.Employee import Employee

class EmployeeDao:
    def saveemployee(self,employee):
        print("DAO: saving employee")
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        query="insert into dbemployee1(emp_id,name,salary) values(%s,%s,%s)"
        values=(employee.id,employee.name,employee.salary)
        cursor.execute(query,values)
        connection.commit()
        cursor.close()
        connection.close()
        print("employee saved successfully")
    
    def getallemployees(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        query = "select emp_id,name,salary from dbemployee1"
        cursor.execute(query)
        rows = cursor.fetchall()
        employees=[]
        for row in rows:
            employee = Employee(row[0],row[1],row[2])
            employees.append(employee)
        cursor.close()
        connection.close()
        return employees

    def getemployeebyid(self,id):
        db = Database()
        connection=db.connect()
        cursor=connection.cursor()
        query = "select * from dbemployee1 where id=%s"
        cursor.execute(query,(id,))
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        if row is not None:
            employee = Employee(row[0],row[1],row[2])
            return employee
        return None
    def update_employee(self,employee):
        db = Database()
        connection=db.connect()
        cursor=connection.cursor()
        query = ("update dbemployee1 set name = %s,salary = %s where emp_id = %s")
        values = (employee.name,employee.salary,employee.id)   
        cursor.execute(query,values)
        connection.commit()
        affectedrows = cursor.rowcount
        cursor.close()
        

    def delete_employee(self,id):
        db = Database()
        connection=db.connect()
        cursor=connection.cursor() 
        query = "delete from dbemployee1 where emp_id =%s"
        cursor.execute(query,(id,))
        connection.commit()
        affectedrows = cursor.rowcount
        cursor.close()
        connection.close()
        return affectedrows
    