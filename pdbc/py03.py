import mysql.connector

conn=mysql.connector.connect(
    host="localhost",user="root",password="Tarunsen@2005"
)

cursor=conn.cursor()
query="create database if not exists employee_analysis_system"
cursor.execute(query)

query="use employee_analysis_system"
cursor.execute(query)

conn.commit()

query=("""create table if not exists department_pdbc(dept_id int primary key,dept_name  varchar(30),location varchar(40))""")

cursor.execute(query)

query="insert ignore into department_pdbc values(%s,%s,%s)"
data=[(1,"IT","Indore"),(2,"HR","Bhopal"),(3,"Finance","Indore"),(4,"Sales","Ujjain"),(5,"Training","Dewas")]
cursor.executemany(query,data)
conn.commit()



query="""create table if not exists employee_pdbc(emp_id int primary key,emp_name  varchar(30),salary decimal(10,2),job_title varchar(50),dept_id int,manager_id int null ,foreign key(dept_id) references department_pdbc(dept_id),foreign key(manager_id) references employee_pdbc(emp_id))"""
cursor.execute(query)

query="insert ignore into employee_pdbc values(%s,%s,%s,%s,%s,%s)"
data = [
    (101, "Amit", 70000.00, "Developer", 1, None),
    (102, "Priya", 55000.00, "Tester", 1, 101),
    (103, "Rahul", 90000.00, "Manager", 1, None),
    (104, "Neha", 45000.00, "HR Executive", 2, None),
    (105, "Karan", 80000.00, "Finance Manager", 3, None),
    (106, "Anjali", 50000.00, "Accountant", 3, 105),
    (107, "Vijay", 40000.00, "Sales Executive", 4, None),
    (108, "Pooja", 60000.00, "Trainer", 5, None)
]
cursor.executemany(query,data)
conn.commit()


print()
print("""MENU
====

===== COMPANY EMPLOYEE MANAGEMENT SYSTEM =====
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
17. Exit""")

choice=int(input("enter choice :"))

match(choice):
      case 1:
           dept_id=int(input("enter department ID :"))
           dept_name=input("enter department ID :")
           location=input("enter location :")
           
           query="insert ignore into department_pdbc values(%s,%s,%s)"
           cursor.execute(query,(dept_id,dept_name,location))
           conn.commit()
           print("department inserted succesfully........")
       
      case 2:
           emp_id=int(input("enter employee ID :"))
           emp_name=input("enter employee Name :")
           salary=float(input("enter salary :"))
           job_title=input("Enter job Title :")
           dept_id=int(input("enter department Id :"))
           manager_id=int(input("enter manager ID :"))
           
           
           query="insert ignore into employee_pdbc values(%s,%s,%s,%s,%s,%s)"
           cursor.execute(query,(emp_id,emp_name,salary,job_title,dept_id,manager_id))     
           conn.commit()
           print("Employee Inserted Successfully....")
      
      case 3:
            query="""select e.emp_id,e.emp_name,e.job_title,e.salary,d.dept_name,d.location from employee_pdbc e inner join department_pdbc d on e.dept_id=d.dept_id"""
            cursor.execute(query)
            result=cursor.fetchall()
            for  i in result:
                 print(i)
                 
      case 4:
            pattern=input("enter pattern :")
            query="""select emp_id,emp_name,job_title,salary from employee_pdbc where emp_name like %s"""           
            cursor.execute(query,("%"+pattern+"%",))
            result=cursor.fetchall()
            for i in result:
                 print(i)  
                 
      case 5:
            salary=int(input("enter salary :"))
            id=int(input("enter id :"))      
            query="update employee_pdbc set salary=%s where emp_id=%s"
            cursor.execute(query,(salary,id))
            print("employee salary updated succesfully....")
            conn.commit()  
            
      case 6:
            emp_id=int(input("enter employee id :"))
            dept_id=int(input("enter dept_id :"))
            query="update department_pdbc d inner join employee_pdbc e on d.dept_id=e.dept_id set e.dept_id=%s where e.emp_id=%s"                    
            cursor.execute(query,(dept_id,emp_id))
            conn.commit()
            print("department updated succesfully")
            
      case 7:
            emp_id=int(input("enter employee id :"))
            query="delete from employee_pdbc where emp_id=%s"
            cursor.execute(query,(emp_id,))
            conn.commit()
            print("emloyee delted successfully...")
            
      case 8:
            query="select d.dept_name,count(e.emp_id) from department_pdbc d inner join employee_pdbc e on d.dept_id=e.dept_id group by d.dept_id"      
            cursor.execute(query)
            result=cursor.fetchall()
            for i in result:
                 print(i)
            conn.commit()
       
      case 9:
           query="select d.dept_name,avg(e.salary) from department_pdbc d inner join employee_pdbc e on d.dept_id=e.dept_id group by d.dept_id" 
           cursor.execute(query)
           result=cursor.fetchall()
           for i in result:
                print(i)    
                
      case 10:
            query="select emp_id,emp_name,salary from employee_pdbc where salary>(select avg(salary) from employee_pdbc)" 
            cursor.execute(query)
            result=cursor.fetchall()
            for i in result:
                 print(i)   
                 
      case 11:
           query="select e.emp_id,e.emp_name,d.dept_name ,e.salary from employee_pdbc e inner join department_pdbc d on e.dept_id=d.dept_id where e.salary>(select avg(e2.salary) from employee_pdbc e2 where d.dept_id=e2.dept_id)"                       
           cursor.execute(query)
           result=cursor.fetchall() 
           for i in result:
                 print(i)    
                 
      case 12:
           query="select emp_id,emp_name,salary from employee_pdbc where dept_id=(select dept_id from department_pdbc where dept_name='IT')"
           cursor.execute(query)
           result=cursor.fetchall() 
           for i in result:
                print(i)    
                
      case 13:
          query="select d.dept_name,count(e.emp_id) from department_pdbc d inner join employee_pdbc e on d.dept_id=e.dept_id group by d.dept_id,d.dept_name having count(e.emp_id)>1"                     
          cursor.execute(query)
          result=cursor.fetchall() 
          for i in result:
                print(i)    
       
      case 14:
          query="select e.emp_name,m.emp_name  from employee_pdbc e inner join employee_pdbc m on m.emp_id=e.manager_id"                    
          cursor.execute(query)
          result=cursor.fetchall() 
          for i in result:
                print(i) 
                
      case 15:
          query="""SELECT 
              d.dept_id AS `Department ID`,
              d.dept_name AS `Department Name`
              FROM department_pdbc d
              LEFT JOIN employee_pdbc e
              ON d.dept_id = e.dept_id
              WHERE e.emp_id IS NULL"""
          cursor.execute(query)
          result=cursor.fetchall() 
          for i in result:
                print(i)  
                
      case 16:
          emp_id = int(input("Enter Employee ID: "))
          emp_name = input("Enter Employee Name: ")
          salary = float(input("Enter Salary: "))
          job_title = input("Enter Job Title: ")
          dept_id = int(input("Enter Department ID: "))
          manager_id = int(input("Enter Manager ID: "))

          query = """
              INSERT INTO employee_pdbc
          VALUES (%s, %s, %s, %s, %s, %s)
             """

          try:
            cursor.execute(query, (emp_id, emp_name, salary, job_title, dept_id, manager_id))
            conn.commit()
            print("Employee inserted successfully!")

          except mysql.connector.IntegrityError:
              conn.rollback()
              print("Invalid Department ID or Manager ID. Please enter existing IDs.")
