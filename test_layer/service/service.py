from database.connection import database_class
from model.model_file import model_class
from dao.dao_file import dao_class
dao = dao_class()


class service_class:
    def add_employee(self,employee):
        if employee.salary < 0:
           print("Salary must be possitive")
           return
        if employee.exp < 0:
           print("Experience must be possitve")
           return
        affected = dao.insert_function(employee)
        if affected > 0:
            print("data inserted successfully :")
    def update_employee(self,id,new_name,new_salary):
                if new_salary < 0:
                    print("Salary must not be negative: ")
                    return
                affected = dao.update_dao(id,new_name,new_salary)
                if affected >=0:
                    print("Updated successfully")


    def show_emp(self):
            result = dao.display_emp()
            for rows in result:
                print(rows.id,rows.name,rows.department,rows.salary,rows.exp)
    def above_average_salary(self):
        return dao.above_average_salary()

    def highest_salary(self):
        return dao.highest_salary()

    
    def department_report(self, dept):
        return dao.depart_wise_employee(dept)


