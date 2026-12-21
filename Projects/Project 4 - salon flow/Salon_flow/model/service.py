class SalonService:
    def __init__(self, service_name, price, duration_minutes, description=None,
                 status="active", service_id=None):
        self.service_id = service_id
        self.service_name = service_name
        self.price = price
        self.duration_minutes = duration_minutes
        self.description = description
        self.status = status


Service = SalonService