class Employee:
    def __init__(self,empoyee_id,employee_name,department,salary):
        self.empoyee_id = empoyee_id
        self.empoyee_name = employee_name
        self.department = department
        self.salary = salary
    def display(self):
        print(f"""{self.empoyee_id} {self.empoyee_name} {self.department} {self.salary} """)
        