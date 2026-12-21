class Staff:
    def __init__(self, staff_name, phone, role, commission_rate, joining_date,
                 status="ACTIVE", salary=0, staff_id=None):
        self.staff_id = staff_id
        self.staff_name = staff_name
        self.phone = phone
        self.role = role
        self.commission_rate = commission_rate
        self.joining_date = joining_date
        self.status = status
        self.salary = salary