from database.database_connection import Database_Class


class ProductDao:
    def __init__(self):
        self.db = Database_Class()

    def add(self, name, purchase_price, selling_price, stock, minimum_stock, status):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "INSERT INTO products (product_name, purchase_price, selling_price, "
                "stock_quantity, minimum_stock, status) VALUES (%s,%s,%s,%s,%s,%s)",
                (name, purchase_price, selling_price, stock, minimum_stock, status),
            )
            connection.commit()
            return cursor.lastrowid
        finally:
            cursor.close()
            connection.close()

    def get_all(self):
        connection = self.db.get_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM products ORDER BY product_id")
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()

    def get_by_id(self, product_id):
        connection = self.db.get_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM products WHERE product_id=%s", (product_id,))
            return cursor.fetchone()
        finally:
            cursor.close()
            connection.close()

    def update(self, product_id, name, purchase_price, selling_price, stock,
               minimum_stock, status):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "UPDATE products SET product_name=%s, purchase_price=%s, selling_price=%s, "
                "stock_quantity=%s, minimum_stock=%s, status=%s WHERE product_id=%s",
                (name, purchase_price, selling_price, stock, minimum_stock, status, product_id),
            )
            connection.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            connection.close()

    def adjust_stock(self, product_id, quantity_change):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "UPDATE products SET stock_quantity=stock_quantity+%s "
                "WHERE product_id=%s",
                (quantity_change, product_id),
            )
            connection.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            connection.close()

    def get_low_stock(self):
        connection = self.db.get_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT * FROM products WHERE stock_quantity < minimum_stock "
                "AND status='active' ORDER BY product_name"
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()


InventoryDao = ProductDao