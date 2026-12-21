import mysql.connector

from dao.expense_dao import ExpenseDao


class ExpenseService:
    def __init__(self):
        self.dao = ExpenseDao()

    def add_expense(self, expense_date, category, amount,
                    description=None, payment_method=None):
        try:
            amount = float(amount)
            if not category.strip() or amount <= 0:
                return "Category is required and amount must be greater than zero."
            expense_id = self.dao.add(
                expense_date, category.strip(), amount,
                description.strip() if description else None,
                payment_method.strip() if payment_method else None,
            )
            return "Expense added successfully. ID: " + str(expense_id)
        except ValueError:
            return "Amount must be a valid number."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def get_all_expenses(self):
        try:
            return self.dao.get_all()
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def update_expense(self, expense_id, expense_date, category, amount,
                       description=None, payment_method=None):
        try:
            amount = float(amount)
            affected = self.dao.update(
                expense_id, expense_date, category.strip(), amount,
                description.strip() if description else None,
                payment_method.strip() if payment_method else None,
            )
            return "Expense updated successfully." if affected else "Expense not found."
        except ValueError:
            return "Amount must be a valid number."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def delete_expense(self, expense_id):
        try:
            affected = self.dao.delete(expense_id)
            return "Expense deleted successfully." if affected else "Expense not found."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)