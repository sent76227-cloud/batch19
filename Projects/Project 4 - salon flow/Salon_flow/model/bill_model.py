class Bill:
    def __init__(self, customer_id, appointment_id=None, total_amount=0,
                 discount_amount=0, tax_amount=0, final_amount=0,
                 status="unpaid", bill_id=None):
        self.bill_id = bill_id
        self.customer_id = customer_id
        self.appointment_id = appointment_id
        self.total_amount = total_amount
        self.discount_amount = discount_amount
        self.tax_amount = tax_amount
        self.final_amount = final_amount
        self.status = status
