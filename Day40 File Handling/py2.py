'''
2. Employee Salary Report

A company stores employee salary information in employees.txt.

Each record contains:

EmployeeID,EmployeeName,Department,Salary
Task

Write a Python program to:

Accept employee details.
Store them in the file.
Read the file.
Display employees whose salary is greater than ₹50,000.
Calculate the average salary.
Sample Input
Enter number of employees: 4

101,Ajay,IT,65000
102,Ravi,HR,45000
103,Priya,IT,72000
104,Amit,Sales,48000
Expected Output
Employees with Salary > 50000
--------------------------------
101  Ajay   IT       65000
103  Priya  IT       72000

Average Salary: 57500.00 '''

with open("employees.txt","w") as f:
    for i in range(4):
        EmployeeID = int(input("Enter employee id: "))
        EmployeeName = input("Enter employee name: ")
        Department = input("Enter department: ")
        Salary = int(input("Enter salary: "))
        f.write(str(EmployeeID) + " " + EmployeeName + " " + Department + " "  + str(Salary) + "\n" )
total_salary = 0 
emp = 0
print('''Employees with Salary > 50000
--------------------------------''')
with open("employees.txt","r") as f:
    data = f.readlines()
    for line in data:
        emp = emp+1
        words = line.split()
        
        total_salary = int(words[3]) + total_salary
        if int(words[3]) > 50000:
            print(line)
avrg = total_salary/emp
print(avrg)

    
    