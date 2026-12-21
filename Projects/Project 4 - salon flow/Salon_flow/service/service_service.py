import mysql.connector

from dao.service_dao import ServiceDao


class ServiceService:
    def __init__(self):
        self.dao = ServiceDao()

    def add_service(self, name, price, duration, description, status="active"):
        try:
            price = float(price)
            duration = int(duration)
            if not name.strip() or price < 0 or duration <= 0:
                return "Service name is required, price cannot be negative, and duration must be positive."
            service_id = self.dao.add(name.strip(), price, duration,
                                      description.strip() if description else None, status)
            return "Service added successfully. ID: " + str(service_id)
        except ValueError:
            return "Price and duration must be valid numbers."
        except mysql.connector.Error as error:
            if getattr(error, "errno", None) == 1062:
                return "This service name already exists."
            return "Database error: " + str(error)

    def get_all_services(self):
        try:
            return self.dao.get_all()
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def get_service_by_id(self, service_id):
        try:
            return self.dao.get_by_id(service_id)
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def update_service(self, service_id, name, price, duration, description, status):
        try:
            price = float(price)
            duration = int(duration)
            affected = self.dao.update(service_id, name.strip(), price, duration,
                                       description.strip() if description else None, status)
            return "Service updated successfully." if affected else "Service not found."
        except ValueError:
            return "Price and duration must be valid numbers."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def delete_service(self, service_id):
        try:
            affected = self.dao.delete(service_id)
            return "Service deleted successfully." if affected else "Service not found."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)
