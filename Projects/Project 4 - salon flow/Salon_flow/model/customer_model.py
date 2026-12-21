class Customer:
    def __init__(self, customer_name, phone, email=None, customer_id=None):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.phone = phone
        self.email = email


# Keep the old name for compatibility with existing code.
Customer_class = Customer