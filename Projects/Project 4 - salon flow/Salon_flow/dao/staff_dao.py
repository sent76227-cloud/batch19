from database.database_connection import Database_Class


class StaffDao:
    def __init__(self):
        self.db = Database_Class()

    def add(self, name, phone, role, commission, joining_date, status, salary):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "INSERT INTO staff (staff_name, phone, role, commission_rate, "
                "joining_date, status, salary) VALUES (%s,%s,%s,%s,%s,%s,%s)",
                (name, phone, role, commission, joining_date, status, salary),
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
            cursor.execute("SELECT * FROM staff ORDER BY staff_id")
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()

    def update(self, staff_id, name, phone, role, commission, joining_date, status, salary):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "UPDATE staff SET staff_name=%s, phone=%s, role=%s, commission_rate=%s, "
                "joining_date=%s, status=%s, salary=%s WHERE staff_id=%s",
                (name, phone, role, commission, joining_date, status, salary, staff_id),
            )
            connection.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            connection.close()
    def delete(self, staff_id):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute("DELETE FROM staff WHERE staff_id=%s", (staff_id,))
            connection.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            connection.close()


staff_Dao = StaffDao