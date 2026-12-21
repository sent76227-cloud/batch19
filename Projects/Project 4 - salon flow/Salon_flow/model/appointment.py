class Appointment:
    def __init__(self, customer_id, appointment_date, appointment_time,
                 status="booked", notes=None, appointment_id=None):
        self.appointment_id = appointment_id
        self.customer_id = customer_id
        self.appointment_date = appointment_date
        self.appointment_time = appointment_time
        self.status = status
        self.notes = notes