from database.database_connection import Database_Class


class CustomerDao:
    def __init__(self):
        self.db = Database_Class()

    def add_customer(self, customer_name, phone, email):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "INSERT INTO customer (customer_name, phone, email) VALUES (%s, %s, %s)",
                (customer_name, phone, email),
            )
            connection.commit()
            return cursor.lastrowid
        finally:
            cursor.close()
            connection.close()

    def get_all_customers(self):
        connection = self.db.get_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT customer_id, customer_name, phone, email, created_at "
                "FROM customer ORDER BY customer_id"
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()

    def get_customer_by_id(self, customer_id):
        connection = self.db.get_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT customer_id, customer_name, phone, email, created_at "
                "FROM customer WHERE customer_id = %s",
                (customer_id,),
            )
            return cursor.fetchone()
        finally:
            cursor.close()
            connection.close()

    def update_customer(self, customer_id, customer_name, phone, email):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "UPDATE customer SET customer_name = %s, phone = %s, email = %s "
                "WHERE customer_id = %s",
                (customer_name, phone, email, customer_id),
            )
            connection.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            connection.close()

    def delete_customer(self, customer_id):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute("DELETE FROM customer WHERE customer_id = %s", (customer_id,))
            connection.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            connection.close()


customer_Dao = CustomerDao