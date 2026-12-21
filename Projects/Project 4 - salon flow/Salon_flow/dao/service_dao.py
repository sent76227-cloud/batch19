from database.database_connection import Database_Class


class ServiceDao:
    def __init__(self):
        self.db = Database_Class()

    def add(self, name, price, duration, description, status):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "INSERT INTO services (service_name, price, duration_minutes, description, status) "
                "VALUES (%s,%s,%s,%s,%s)",
                (name, price, duration, description, status),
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
            cursor.execute("SELECT * FROM services ORDER BY service_id")
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()

    def get_by_id(self, service_id):
        connection = self.db.get_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM services WHERE service_id=%s", (service_id,))
            return cursor.fetchone()
        finally:
            cursor.close()
            connection.close()

    def update(self, service_id, name, price, duration, description, status):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "UPDATE services SET service_name=%s, price=%s, duration_minutes=%s, "
                "description=%s, status=%s WHERE service_id=%s",
                (name, price, duration, description, status, service_id),
            )
            connection.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            connection.close()

    def delete(self, service_id):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute("DELETE FROM services WHERE service_id=%s", (service_id,))
            connection.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            connection.close()


service_Dao = ServiceDao