import mysql.connector

from dao.billing_dao import BillDao


class BillingService:
    def __init__(self):
        self.dao = BillDao()

    def create_bill(self, appointment_id, customer_id, discount=0, tax=0):
        try:
            appointment_id = int(appointment_id)
            customer_id = int(customer_id)
            discount = float(discount)
            tax = float(tax)
            if discount < 0 or tax < 0:
                return "Discount and tax cannot be negative."
            appointment = None
            bill_id = self.dao.create_bill(appointment_id, customer_id,
                                           discount, tax, 0)
            bill = self.dao.get_by_id(bill_id)
            total = float(bill["total_amount"])
            final_amount = total - discount + tax
            if final_amount < 0:
                final_amount = 0
            self.dao.update_final_amount(bill_id, final_amount)
            return "Bill created successfully. ID: " + str(bill_id)
        except ValueError:
            return "IDs and amounts must be valid numbers."
        except mysql.connector.Error as error:
            if getattr(error, "errno", None) == 1452:
                return "Appointment or customer ID does not exist."
            return "Database error: " + str(error)

    def get_all_bills(self):
        try:
            return self.dao.get_all()
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def get_bill(self, bill_id):
        try:
            return self.dao.get_by_id(int(bill_id))
        except ValueError:
            return "Bill ID must be a number."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def mark_paid(self, bill_id):
        try:
            affected = self.dao.mark_paid(int(bill_id))
            return "Bill marked as paid." if affected else "Bill not found."
        except ValueError:
            return "Bill ID must be a number."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)