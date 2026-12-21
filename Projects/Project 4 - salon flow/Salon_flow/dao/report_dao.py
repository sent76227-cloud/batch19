from database.database_connection import Database_Class


class ReportDao:
    def __init__(self):
        self.db = Database_Class()

    def _one_value(self, query, values=None):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(query, values)
            row = cursor.fetchone()
            return row[0] if row else 0
        finally:
            cursor.close()
            connection.close()

    def daily_sales(self, report_date):
        return self._one_value(
            "SELECT COALESCE(SUM(final_amount),0) FROM bills "
            "WHERE bill_date=%s",
            (report_date,),
        )

    def monthly_sales(self, year, month):
        return self._one_value(
            "SELECT COALESCE(SUM(final_amount),0) FROM bills "
            "WHERE YEAR(bill_date)=%s AND MONTH(bill_date)=%s",
            (year, month),
        )

    def daily_expenses(self, report_date):
        return self._one_value(
            "SELECT COALESCE(SUM(amount),0) FROM expenses WHERE expense_date=%s",
            (report_date,),
        )

    def monthly_expenses(self, year, month):
        return self._one_value(
            "SELECT COALESCE(SUM(amount),0) FROM expenses "
            "WHERE YEAR(expense_date)=%s AND MONTH(expense_date)=%s",
            (year, month),
        )

    def top_services(self, limit=5):
        connection = self.db.get_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT s.service_name, COUNT(*) AS booking_count, "
                "SUM(s.price) AS total_sales "
                "FROM appointment_services aps "
                "JOIN services s ON s.service_id=aps.service_id "
                "GROUP BY s.service_id, s.service_name "
                "ORDER BY booking_count DESC LIMIT %s",
                (limit,),
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()
