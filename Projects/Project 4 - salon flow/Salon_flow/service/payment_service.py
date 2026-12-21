import mysql.connector

from dao.payment_dao import PaymentDao
from dao.billing_dao import BillDao


class PaymentService:
    def __init__(self):
        self.dao = PaymentDao()
        self.bill_dao = BillDao()

    def add_payment(self, bill_id, payment_date, amount, method, notes=None):
        try:
            bill_id = int(bill_id)
            amount = float(amount)
            if amount <= 0:
                return "Payment amount must be greater than zero."
            bill = self.bill_dao.get_by_id(bill_id)
            if not bill:
                return "Bill not found."
            payment_id = self.dao.add(bill_id, payment_date, amount,
                                      method.strip(), notes.strip() if notes else None)
            payments = self.dao.get_by_bill(bill_id)
            paid = sum(float(payment["amount"]) for payment in payments)
            if paid >= float(bill["final_amount"]):
                self.bill_dao.mark_paid(bill_id)
            return "Payment recorded successfully. ID: " + str(payment_id)
        except ValueError:
            return "Bill ID and amount must be valid numbers."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def get_all_payments(self):
        try:
            return self.dao.get_all()
        except mysql.connector.Error as error:
            return "Database error: " + str(error)
