import mysql.connector

from dao.customer_dao import CustomerDao


class Customer_Service:
    def __init__(self):
        self.dao = CustomerDao()

    def insert_customer(self, customer_name, phone, email=None):
        customer_name = customer_name.strip()
        phone = phone.strip()
        email = email.strip() if email else None
        if not customer_name:
            return "Customer name is required."
        if not phone or not phone.isdigit() or len(phone) > 15:
            return "Phone number must contain 1 to 15 digits."
        try:
            customer_id = self.dao.add_customer(customer_name, phone, email)
            return "Customer added successfully. ID: " + str(customer_id)
        except mysql.connector.Error as error:
            if getattr(error, "errno", None) == 1062:
                return "This phone number already exists."
            return "Database error: " + str(error)

    def get_all_customers(self):
        try:
            return self.dao.get_all_customers()
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def get_customer_by_id(self, customer_id):
        try:
            return self.dao.get_customer_by_id(customer_id)
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def update_customer(self, customer_id, customer_name, phone, email=None):
        customer_name = customer_name.strip()
        phone = phone.strip()
        email = email.strip() if email else None
        if not customer_name or not phone:
            return "Name and phone number are required."
        try:
            affected = self.dao.update_customer(customer_id, customer_name, phone, email)
            return "Customer updated successfully." if affected else "Customer not found."
        except mysql.connector.Error as error:
            if getattr(error, "errno", None) == 1062:
                return "This phone number already exists."
            return "Database error: " + str(error)

    def delete_customer(self, customer_id):
        try:
            affected = self.dao.delete_customer(customer_id)
            return "Customer deleted successfully." if affected else "Customer not found."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)