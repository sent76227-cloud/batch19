from database.database_connection import Database_Class


class BillDao:
    def __init__(self):
        self.db = Database_Class()

    def create_bill(self, appointment_id, customer_id, discount, tax, final_amount):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "SELECT SUM(s.price) FROM appointment_services aps "
                "JOIN services s ON s.service_id=aps.service_id "
                "WHERE aps.appointment_id=%s",
                (appointment_id,),
            )
            total = cursor.fetchone()[0] or 0
            cursor.execute(
                "INSERT INTO bills (appointment_id, customer_id, bill_date, "
                "total_amount, discount_amount, tax_amount, final_amount, status) "
                "VALUES (%s,%s,CURDATE(),%s,%s,%s,%s,'unpaid')",
                (appointment_id, customer_id, total, discount, tax, final_amount),
            )
            bill_id = cursor.lastrowid
            cursor.execute(
                "INSERT INTO bill_items (bill_id, item_type, item_id, quantity, "
                "unit_price, total_price) "
                "SELECT %s, 'service', aps.service_id, 1, s.price, s.price "
                "FROM appointment_services aps "
                "JOIN services s ON s.service_id=aps.service_id "
                "WHERE aps.appointment_id=%s",
                (bill_id, appointment_id),
            )
            connection.commit()
            return bill_id
        except Exception:
            connection.rollback()
            raise
        finally:
            cursor.close()
            connection.close()

    def get_all(self):
        connection = self.db.get_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT b.*, c.customer_name, c.phone "
                "FROM bills b JOIN customer c ON c.customer_id=b.customer_id "
                "ORDER BY b.bill_id DESC"
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()

    def get_by_id(self, bill_id):
        connection = self.db.get_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM bills WHERE bill_id=%s", (bill_id,))
            bill = cursor.fetchone()
            if bill:
                cursor.execute("SELECT * FROM bill_items WHERE bill_id=%s", (bill_id,))
                bill["items"] = cursor.fetchall()
            return bill
        finally:
            cursor.close()
            connection.close()

    def mark_paid(self, bill_id):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute("UPDATE bills SET status='paid' WHERE bill_id=%s", (bill_id,))
            connection.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            connection.close()

    def update_final_amount(self, bill_id, final_amount):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "UPDATE bills SET final_amount=%s WHERE bill_id=%s",
                (final_amount, bill_id),
            )
            connection.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            connection.close()


billing_Dao = BillDao