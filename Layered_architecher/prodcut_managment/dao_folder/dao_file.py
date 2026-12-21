from database_folder.database import database_class
from model_folder.model_file import Product_class
class dao_class:
    def add_prodcut(self,product):
        db = database_class()
        conn = db.conn
        cur = conn.cursor()
        query = ("insert into product(id,name,price) values (%s,%s,%s)")
        values = (product.id,product.name,product.price)
        cur.execute(query,values)
        affected  = cur.rowcount
        conn.commit()
        cur.close()
        conn.close()
        return affected

    def get_product(self):
        db = database_class()
        conn = db.conn
        cur = conn.cursor()       
        query = ("select * from product")
        cur.execute(query)
        result = cur.fetchall()
        student = []
        for i in result:
            stu = Product_class(i[0],i[1],i[2])
            student.append(stu)
        cur.close()
        conn.close()
        return student

    def get_product_info(self,product_id):
        db = database_class()
        conn = db.conn
        cur = conn.cursor() 
        query = ("select * from product where id = %s")
        cur.execute(query,(product_id,))
        result = cur.fetchone()
        
        cur.close()
        conn.close()
        return result

    def update_product(self,product):
        db = database_class()
        conn = db.conn
        cur = conn.cursor() 
        query = ("update  product set name = %s,price = %s where id = %s ")
        values = [product.name,product.price,product.id]
        cur.execute(query,values)
        affected = cur.rowcount
        conn.commit()
        cur.close()
        conn.close()
        
        return affected
    def delete_product(self,product_id):
        db = database_class()
        conn = db.conn
        cur = conn.cursor() 
        query = ("delete from product where id = %s")
        cur.execute(query,(product_id,))
        affect = cur.rowcount
        conn.commit()
        cur.close()
        conn.close()
        
        return affect
               

    
    
        
        
        
        
            
        
    
        
        
        
        
        