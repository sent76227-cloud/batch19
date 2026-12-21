import mysql.connector

from dao.staff_dao import StaffDao


class StaffService:
    def __init__(self):
        self.dao = StaffDao()

    def add_staff(self, name, phone, role, commission, joining_date, status, salary):
        if not name.strip() or not phone.strip() or not role.strip():
            return "Name, phone and role are required."
        try:
            commission = float(commission)
            salary = float(salary)
            if commission < 0 or commission > 100 or salary < 0:
                return "Commission must be 0 to 100 and salary cannot be negative."
            staff_id = self.dao.add(name.strip(), phone.strip(), role.strip(),
                                    commission, joining_date, status, salary)
            return "Staff added successfully. ID: " + str(staff_id)
        except ValueError:
            return "Commission and salary must be valid numbers."
        except mysql.connector.Error as error:
            if getattr(error, "errno", None) == 1062:
                return "This phone number already exists."
            return "Database error: " + str(error)

    def get_all_staff(self):
        try:
            return self.dao.get_all()
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def update_staff(self, staff_id, name, phone, role, commission,
                     joining_date, status, salary):
        try:
            commission = float(commission)
            salary = float(salary)
            affected = self.dao.update(staff_id, name.strip(), phone.strip(), role.strip(),
                                       commission, joining_date, status, salary)
            return "Staff updated successfully." if affected else "Staff not found."
        except ValueError:
            return "Commission and salary must be valid numbers."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def delete_staff(self, staff_id):
        try:
            affected = self.dao.delete(staff_id)
            return "Staff deleted successfully." if affected else "Staff not found."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)