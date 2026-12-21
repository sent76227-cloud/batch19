import mysql.connector

from dao.report_dao import ReportDao


class ReportService:
    def __init__(self):
        self.dao = ReportDao()

    def daily_report(self, report_date):
        try:
            sales = self.dao.daily_sales(report_date)
            expenses = self.dao.daily_expenses(report_date)
            return {
                "sales": sales,
                "expenses": expenses,
                "profit": sales - expenses,
            }
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def monthly_report(self, year, month):
        try:
            year = int(year)
            month = int(month)
            sales = self.dao.monthly_sales(year, month)
            expenses = self.dao.monthly_expenses(year, month)
            return {
                "sales": sales,
                "expenses": expenses,
                "profit": sales - expenses,
            }
        except ValueError:
            return "Year and month must be valid numbers."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def top_services(self):
        try:
            return self.dao.top_services()
        except mysql.connector.Error as error:
            return "Database error: " + str(error)
