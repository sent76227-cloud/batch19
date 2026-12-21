class Expense:
    def __init__(self, expense_date, category, amount,
                 description=None, payment_method=None, expense_id=None):
        self.expense_id = expense_id
        self.expense_date = expense_date
        self.category = category
        self.amount = amount
        self.description = description
        self.payment_method = payment_method
