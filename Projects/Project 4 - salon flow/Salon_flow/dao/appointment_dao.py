from database.database_connection import Database_Class


class AppointmentDao:
    def __init__(self):
        self.db = Database_Class()

    def add(self, customer_id, appointment_date, appointment_time, status, notes, service_ids):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "INSERT INTO appointments (appointment_date, appointment_time, status, "
                "notes, customer_id) VALUES (%s,%s,%s,%s,%s)",
                (appointment_date, appointment_time, status, notes, customer_id),
            )
            appointment_id = cursor.lastrowid
            for service_id in service_ids:
                cursor.execute(
                    "INSERT INTO appointment_services (appointment_id, service_id) "
                    "VALUES (%s,%s)",
                    (appointment_id, service_id),
                )
            connection.commit()
            return appointment_id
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
                "SELECT a.*, c.customer_name, c.phone "
                "FROM appointments a JOIN customer c ON c.customer_id=a.customer_id "
                "ORDER BY a.appointment_date DESC, a.appointment_time DESC"
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()

    def get_by_id(self, appointment_id):
        connection = self.db.get_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT a.*, c.customer_name, c.phone "
                "FROM appointments a JOIN customer c ON c.customer_id=a.customer_id "
                "WHERE a.appointment_id=%s",
                (appointment_id,),
            )
            appointment = cursor.fetchone()
            if appointment:
                cursor.execute(
                    "SELECT s.service_id, s.service_name, s.price, s.duration_minutes "
                    "FROM appointment_services aps "
                    "JOIN services s ON s.service_id=aps.service_id "
                    "WHERE aps.appointment_id=%s",
                    (appointment_id,),
                )
                appointment["services"] = cursor.fetchall()
            return appointment
        finally:
            cursor.close()
            connection.close()

    def update_status(self, appointment_id, status):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "UPDATE appointments SET status=%s WHERE appointment_id=%s",
                (status, appointment_id),
            )
            connection.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            connection.close()


appointment_Dao = AppointmentDao