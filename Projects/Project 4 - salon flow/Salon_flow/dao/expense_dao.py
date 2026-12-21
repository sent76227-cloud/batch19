from database.database_connection import Database_Class


class ExpenseDao:
    def __init__(self):
        self.db = Database_Class()

    def add(self, expense_date, category, amount, description, payment_method):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "INSERT INTO expenses (expense_date, category, amount, description, payment_method) "
                "VALUES (%s,%s,%s,%s,%s)",
                (expense_date, category, amount, description, payment_method),
            )
            connection.commit()
            return cursor.lastrowid
        finally:
            cursor.close()
            connection.close()

    def get_all(self):
        connection = self.db.get_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM expenses ORDER BY expense_date DESC, expense_id DESC")
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()

    def update(self, expense_id, expense_date, category, amount, description, payment_method):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "UPDATE expenses SET expense_date=%s, category=%s, amount=%s, "
                "description=%s, payment_method=%s WHERE expense_id=%s",
                (expense_date, category, amount, description, payment_method, expense_id),
            )
            connection.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            connection.close()

    def delete(self, expense_id):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute("DELETE FROM expenses WHERE expense_id=%s", (expense_id,))
            connection.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            connection.close()