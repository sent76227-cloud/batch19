import mysql.connector

from dao.inventory_dao import ProductDao


class InventoryService:
    def __init__(self):
        self.dao = ProductDao()

    def add_product(self, name, purchase_price, selling_price,
                    stock_quantity=0, minimum_stock=5, status="active"):
        try:
            purchase_price = float(purchase_price)
            selling_price = float(selling_price)
            stock_quantity = int(stock_quantity)
            minimum_stock = int(minimum_stock)
            if not name.strip() or purchase_price < 0 or selling_price < 0:
                return "Product name is required and prices cannot be negative."
            if stock_quantity < 0 or minimum_stock < 0:
                return "Stock quantities cannot be negative."
            product_id = self.dao.add(name.strip(), purchase_price, selling_price,
                                      stock_quantity, minimum_stock, status)
            return "Product added successfully. ID: " + str(product_id)
        except ValueError:
            return "Prices and stock quantities must be valid numbers."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def get_all_products(self):
        try:
            return self.dao.get_all()
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def get_low_stock(self):
        try:
            return self.dao.get_low_stock()
        except mysql.connector.Error as error:
            return "Database error: " + str(error)

    def adjust_stock(self, product_id, quantity_change):
        try:
            quantity_change = int(quantity_change)
            product = self.dao.get_by_id(product_id)
            if not product:
                return "Product not found."
            new_stock = product["stock_quantity"] + quantity_change
            if new_stock < 0:
                return "Stock cannot become negative."
            affected = self.dao.adjust_stock(product_id, quantity_change)
            return "Stock updated successfully." if affected else "Product not found."
        except ValueError:
            return "Stock quantity change must be a whole number."
        except mysql.connector.Error as error:
            return "Database error: " + str(error)