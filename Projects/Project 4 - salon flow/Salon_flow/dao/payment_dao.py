from database.database_connection import Database_Class


class PaymentDao:
    def __init__(self):
        self.db = Database_Class()

    def add(self, bill_id, payment_date, amount, method, notes):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "INSERT INTO payments (bill_id, payment_date, amount, payment_method, notes) "
                "VALUES (%s,%s,%s,%s,%s)",
                (bill_id, payment_date, amount, method, notes),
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
            cursor.execute("SELECT * FROM payments ORDER BY payment_id DESC")
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()

    def get_by_bill(self, bill_id):
        connection = self.db.get_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT * FROM payments WHERE bill_id=%s ORDER BY payment_id",
                (bill_id,),
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()
