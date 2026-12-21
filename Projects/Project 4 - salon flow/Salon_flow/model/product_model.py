class Product:
    def __init__(self, product_name, purchase_price, selling_price,
                 stock_quantity=0, minimum_stock=5, status="active", product_id=None):
        self.product_id = product_id
        self.product_name = product_name
        self.purchase_price = purchase_price
        self.selling_price = selling_price
        self.stock_quantity = stock_quantity
        self.minimum_stock = minimum_stock
        self.status = status
