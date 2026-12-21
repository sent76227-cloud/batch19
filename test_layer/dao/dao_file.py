from database.connection import database_class
from model.model_file import model_class


class dao_class:
    def insert_function(self,employee):
        db = database_class()
        conn = db.conn
        cur = conn.cursor()
        query = ("insert into employee(emp_id,emp_name,department,salary,experience) values (%s,%s,%s,%s,%s)")
        values = [employee.id,employee.name,employee.department,employee.salary,employee.exp]
        cur.execute(query,values)
        affected = cur.rowcount
        conn.commit()
        cur.close()
        conn.close()
        return affected

    def update_dao(self,id,new_name,new_salary):
        db = database_class()
        conn = db.conn
        cur = conn.cursor()
        query = ("select * from employee where emp_id  = %s")
        cur.execute(query,(id,))
        if cur.rowcount >= 1:
            query = ("update  employee set emp_name = %s,salary = %s where emp_id = %s ") 
            cur.execute(query,(new_name,new_name,id))      
            affected = cur.rowcount
            conn.commit()
            cur.close()
            conn.close()
            return affected
        else:
            return 0
    def display_emp(self):
        db = database_class()
        conn = db.conn
        cur = conn.cursor()
        query = ("select * from employee order by salary asc")
        cur.execute(query)            
        result = cur.fetchall()
        emp = []
        for i in result:
            employeee = model_class(i[0],i[1],i[2],i[3],i[4])
            emp.append(employeee)
        cur.close()
        conn.close()
        return emp

    

    def department_report(self, dept):
        con = get_connection()
        cur = con.cursor()
        cur.execute("SELECT * FROM employee WHERE department=%s", (dept,))
        data = cur.fetchall()
        cur.execute("SELECT COUNT(*), AVG(salary) FROM employee WHERE department=%s", (dept,))
        stats = cur.fetchone()
        con.close()
        return data, stats
    
    def above_average_salary(self):
        db = database_class()
        conn = db.conn
        cur = conn.cursor()
        query = ("SELECT * FROM employee WHERE salary > (SELECT AVG(salary) FROM employee)")
        cur.execute(query)
        result = cur.fetchall()
        emp = []
        for i in result:
            employee = model_class(i[0], i[1], i[2], i[3], i[4])
            emp.append(employee)
        cur.close()
        conn.close()
        return emp

    def highest_salary(self):
        db = database_class()
        conn = db.conn
        cur = conn.cursor()
        query = ("SELECT * FROM employee WHERE salary = (SELECT MAX(salary) FROM employee)")
        cur.execute(query)
        result = cur.fetchall()
        emp = []
        for i in result:
            employee = model_class(i[0], i[1], i[2], i[3], i[4])
            emp.append(employee)
        cur.close()
        conn.close()
        return emp


    def depart_wise_employee(self, departname):
            db = database_class()
            conn = db.conn
            cur = conn.cursor()
            query = "SELECT * FROM employee WHERE department = %s"
            cur.execute(query, (departname,))
            result = cur.fetchall()
            emp = []
            for i in result:
                employee = model_class(i[0], i[1], i[2], i[3], i[4])
                emp.append(employee)
        
            cur.execute("SELECT COUNT(*), AVG(salary) FROM employee WHERE department = %s", (departname,))
            stats = cur.fetchone()
        
            cur.close()
            conn.close()
            return emp, stats