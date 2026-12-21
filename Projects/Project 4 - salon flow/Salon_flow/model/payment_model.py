class Payment:
    def __init__(self, bill_id, amount, payment_method,
                 payment_date=None, notes=None, payment_id=None):
        self.payment_id = payment_id
        self.bill_id = bill_id
        self.amount = amount
        self.payment_method = payment_method
        self.payment_date = payment_date
        self.notes = notes
