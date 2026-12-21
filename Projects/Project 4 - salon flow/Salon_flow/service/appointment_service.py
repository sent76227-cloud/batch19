import mysql.connector

from dao.appointment_dao import AppointmentDao


class AppointmentService:
    def __init__(self):
        self.dao = AppointmentDao()

    def add_appointment(self, customer_id, appointment_date, appointment_time,
                        service_ids, status="booked", notes=None):
        try:
            customer_id = int(customer_id)
            if not service_ids:
                return "Select at least one service."
            if status not in ("booked", "completed", "cancelled", "no_show"):
                status = "booked"
            appointment_id = self.dao.add(
                customer_id, appointment_date, appointment_time,
                status, notes.strip() if notes else None,
                [int(service_id) for service_id in service_ids],
            )
            return "Appointment booked successfully. ID: " + str(appointment_id)
        except ValueError:
            return "Customer and service IDs must be valid numbers."
        except mysql.connector.Error as error:
            if getattr(error, "errno", None) == 1452:
                return "Customer or service ID does not exist."
            return "Database error: " + str(error)

    def get_all_appointments(self):
        try:
            return self.dao.get_all()
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def get_appointment(self, appointment_id):
        try:
            return self.dao.get_by_id(int(appointment_id))
        except ValueError:
            return "Appointment ID must be a number."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def update_status(self, appointment_id, status):
        try:
            affected = self.dao.update_status(int(appointment_id), status)
            return "Appointment status updated." if affected else "Appointment not found."
        except ValueError:
            return "Appointment ID must be a number."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)