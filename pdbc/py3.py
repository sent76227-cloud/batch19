import mysql.connector
conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password= "Tarunsen@2005")
cur = conn.cursor()
query = ("create database if not exists company_department_emp")
cur.execute(query)
print("database created successfully: ")
query = ("use company_department_emp")
cur.execute(query)
query = ("create table if not exists department_pdbc(dept_id int primary key  ,dept_name varchar(50),location varchar(40))")
cur.execute(query)
query  = ("insert ignore into department_pdbc  values (%s,%s,%s)")
data = [(1,"IT","indore"),(2,"Hr","Bhopal"),(3,"Finance","Indore",),(4,"Sales","Ujjain"),(5,"Training","Dewas")]
cur.executemany(query,data)
conn.commit()

query = ("create table if not exists employee_pdbc(emp_id int primary key,emp_name varchar(60),salary decimal(10,2),job_title varchar(50),dept_id int, foreign key(dept_id ) references department_pdbc(dept_id),  manager_id int,foreign key (manager_id) references employee_pdbc(emp_id))")
cur.execute(query)

query = ("INSERT ignore INTO employee_pdbc VALUES(%s,%s,%s,%s,%s,%s)")

data = [(101, "Amit", 70000.00, "Developer", 1, None), (102, "Priya", 55000.00, "Tester", 1, 101), (103, "Rahul", 90000.00, "Manager", 1, None), (104, "Neha", 45000.00, "HR Executive", 2, None), (105, "Karan", 80000.00, "Finance Manager", 3, None), (106, "Anjali", 50000.00, "Accountant", 3, 105), (107, "Vijay", 40000.00, "Sales Executive", 4, None), (108, "Pooja", 60000.00, "Trainer", 5, None)]

cur.executemany(query, data)
conn.commit()

class employee:
    def __init__(self,emp_id,emp_name,job_title,salary,dept_name):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.salary = salary
        self.job_title = job_title
        self.dept_name = dept_name
        
        



print('''===== COMPANY EMPLOYEE MANAGEMENT SYSTEM =====
1. Add Department
2. Add Employee
3. Display All Employees with Department
4. Search Employee by Name
5. Update Employee Salary
6. Update Employee Department
7. Delete Employee
8. Display Department-wise Employee Count
9. Display Department-wise Average Salary
10. Display Employees Earning More Than Average Salary
11. Display Employees Earning More Than Their Department Average
12. Display Employees Working in the IT Department
13. Display Departments Having More Than One Employee
14. Display Employee and Manager Names using Self Join
15. Display Departments with No Employees
16. Test Foreign Key Constraint
17. Exit
''')
while True:
    choice =  int(input("Enter your choice: "))
    match (choice):
        case 1:
            dept_id = int(input("Enter department id: "))
            dept_name = input("Enter department name: ")
            location  = input("Enter location: ")
            query = ("insert into department_pdbc values (%s,%s,%s)")
            cur.execute(query,(dept_id,dept_name,location))
            conn.commit()
        case 2 :
            emp_id = int(input("Enter employee id: "))
            emp_name = input("Enter employee name: ")
            salary  = float(input("enter salary: "))
            job_title = input("Enter job title: ")
            deppt_id = int(input("Enter department id: "))
            mang_id = int(input("Enter manager id: "))

            query = ("insert into employee_pdbc values(%s,%s,%s,%s,%s,%s)")
            cur.execute(query,(emp_id,emp_name,salary,job_title,deppt_id,mang_id))
            conn.commit()
            print("Employee data inserted successfully: ")
        case 3:
            query = ("select ep.emp_id,ep.emp_name,ep.job_title,ep.salary,dp.dept_name from employee_pdbc ep inner join department_pdbc dp on dp.dept_id = ep.dept_id ")
            #query = ("select * from employee_pdbc")
            cur.execute(query)
            result = cur.fetchall()
            emp = []
            for i in result:
                em = employee(i[0],i[1],i[2],i[3],i[4])
                
                emp.append(em)
            for row in emp:
                print(row.emp_id,row.emp_name,row.job_title,row.salary,row.dept_name)
        case 4:
            search = input("Enter employee name to search: ")
            query = ("select * from employee_pdbc where emp_name like %s")
            cur.execute( query,("%"+search+"%",))
            result = cur.fetchall()
            for i in result:
                print(i)
        case 5 :
            emp_id = int(input("Enter employee id: "))
            salary = float(input("Enter salary: "))
            query = ("update employee_pdbc set salary = %s where emp_id = %s")
            cur.execute(query,(salary,emp_id))
            conn.commit()
            print("Salary updated successfully: ")
        case 6:
            emp_id = int(input("Enter employee id: "))
            dept_id = int(input("Enter department id: "))

            query = ("update employee_pdbc set dept_id = %s where emp_id = %s")
            cur.execute(query,(deppt_id,emp_id))
            conn.commit()
            print("employee department updated successfully")
        case 7 :
            emp_id = int(input("enter employee id : "))
            query = ("delete from employee_pdbc where emp_id = %s")
            cur.execute(query,(emp_id,))
            conn.commit()
            print("Employee delete successfully : ")
        case 8:
            query = ("select dp.dept_name,count(emp_id) from department_pdbc dp inner join employee_pdbc ep on ep.dept_id = dp.dept_id group by dp.dept_name")
            cur.execute(query)
            result = cur.fetchall()
            for i in result:
                print(i) 
        case 9:
            query = ("select dp.dept_name,avg(ep.salary) from department_pdbc dp inner join employee_pdbc ep on ep.dept_id = dp.dept_id group by dp.dept_name")
            cur.execute(query)
            result = cur.fetchall()
            for i in result:
                print(i)            
        case 10:
            query = ("select emp_id,emp_name,salary from employee_pdbc where salary > (select avg(salary) from employee_pdbc)")
            cur.execute(query)
            result = cur.fetchall()
            for i in result:
                print(i)             
        case 11:
            pass
        case 12:
            query = (" select * from employee_pdbc where dept_id = (select dept_id from department_pdbc where dept_name = %s)")
            cur.execute(query,("IT",))
            result = cur.fetchall()
            for i in result:
                print(i)
        case 13:
            query = ("select dp.dept_name,count(ep.emp_id) as count from department_pdbc dp inner join employee_pdbc ep on ep.dept_id = dp.dept_id group by dp.dept_name having count >= 2 ")
            cur.execute(query)
            result = cur.fetchall()
            for i in result:
                print(i)
        case 14:
            query = ("select e.emp_name,m.emp_name  from employee_pdbc e inner join employee_pdbc m on e.emp_id = m.manager_id;")
            cur.execute(query)
            result = cur.fetchall()
            for i in result:
                print(i)           
        case 15:
            query = ("select * from department_pdbc where dept_id not in (select dept_id from employee_pdbc)")
            cur.execute(query)
            result = cur.fetchall()
            for i in result:
                print(i) 
        case 16:
            print("foreign key constraint test" )
        case 17:
            print("thank you ")
            break
        case _:
            print("Invalide choice please enter valide input ")