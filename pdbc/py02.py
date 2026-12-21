import mysql.connector as mysql
conn = mysql.connect(host = "localhost",user= "root",password="Tarunsen@2005")
cur =  conn.cursor()

query = ("create database if not exists xyz ")
cur.execute(query)
query = ("use xyz")
cur.execute(query)
query = ("create table if not exists customer_order_pdbc (cus_id int primary key,cus_name varchar(30),city varchar(30),email varchar(30))")
cur.execute(query)
query = ("insert ignore into customer_order_pdbc values (%s,%s,%s,%s)")
data = [
    (101,"Amit","indore","amit@gmail.com"),
    (102,"Priya","Bhopal","priya@gmail.com"),
    (103,"Rahul","Indore","rahul@gmail.com"),
    (104,"Neha","Ujjain","neha@gmail.com"),
    (105,"karan","Dewas","karan@gmail.com")
    ]
cur.executemany(query,data)

conn.commit()

query = ("create table if not exists product_order_pdbc(product_id int primary key,product_name varchar(80),category varchar(50),price decimal(10,2),stock int)")

cur.execute(query) 
conn.commit()
query = ("insert ignore into product_order_pdbc values (%s,%s,%s,%s,%s)")
data = [
    (101,"laptop","electronics",55000.00,10),
    (102,"mouse","electronics",800.00,50),
    (103,"keyboard","electronics",1500.00,30),
    (104,"notebook","statinoery",100.00,100),
    (105,"monitor","electronics",12000.00,15),
    (106,"pen","stationery",20.00,200)
    ]
cur.executemany(query,data)
conn.commit()

query = ("create table if not exists customer_order_details_pdbc(order_id int primary key,customer_id int,product_id int,quantity int,order_status varchar(30))")
cur.execute(query)
query = ("insert ignore customer_order_details_pdbc values(%s,%s,%s,%s,%s)")
data = [
    (1001,1,101,1,"delivered"),
    (1002,1,102,2,"delivered"),
    (1003,2,103,1,"shipped"),
    (1004,3,105,2,"delivered"),
    (1005,3,104,5,"pending"),
    (1006,4,101,1,"pending"),
    (1007,5,106,10,"delivered")
]
cur.executemany(query,data)
print('''
      ===== ONLINE SHOPPING ORDER MANAGEMENT =====
1. Add Customer
2. Add Product
3. Place Order
4. Display All Orders with Customer and Product Details
5. Search Customer by Name
6. Update Product Price
7. Update Order Status
8. Delete Order
9. Display Customer-wise Total Purchase Amount
10. Display Products Costing More Than Average Product Price
11. Display Customers Who Have Placed at Least One Order
12. Display Customers Who Have Not Placed Any Order
13. Exit

    ''')


while True:
    choice = int(input("Enter your choice :"))
    match(choice):
        case 1:
            cus_id = int(input("enter customer id: "))
            cus_name = input("customer name: ")
            cus_city = input("Enter city")
            cus_email = input("enter email: ")
            query = ("insert into customer_order_pdbc values(%s,%s,%s,%s) ")
            
            cur.execute(query,(cus_id,cus_name,cus_city,cus_email))
            
            conn.commit()
            print("customer inserted successfully")
        case 2:
            pro_id = int(input("enter product id: "))
            pro_name = input("Enter product name: ")
            pro_cat = input("Electronics: ")
            pro_price = int(input("Enter price: "))
            pro_stock = int(input("enter stock: "))

            query = ("insert into  product_order_pdbc values(%s,%s,%s,%s,%s)")
            cur.execute(query,(pro_id,pro_name,pro_cat,pro_price,pro_stock))
            conn.commit()
            print("Prodcut inserted successfully ")
        case 3:
            ord_id = int(input("Enter order: "))
            ord_cur_id = int(input("Enter order id: "))
            ord_pro_id = int(input("enter product id: "))
            ord_quantity = int(input("enter quantity: "))
            ord_status = input("Enter status: ")

            query = ("insert into customer_order_details_pdbc values(%s,%s,%s,%s,%s)")
            cur.execute(query,(ord_id,ord_cur_id,ord_pro_id,ord_quantity,ord_status))
            

            print("Order placed successfully: ")

        case 4:
            query = ("SELECT cod.order_id,cop.cus_name,po.product_name,cod.quantity,po.price,(cod.quantity*po.price) AS total_amount,cod.order_status FROM customer_order_pdbc cop INNER JOIN customer_order_details_pdbc cod ON cop.cus_id=cod.customer_id INNER JOIN product_order_pdbc po ON po.product_id=cod.product_id;")
            cur.execute(query)
            result = cur.fetchall()
            for i in result:
                print(i)
        case 5:
            name = input("enter  customer name: ")
            
            query = ("select * from customer_order_pdbc where cus_name like %s ")
            cur.execute(query,["%"+name+"%"])
            result = cur.fetchall()
            for i in result:
                print(i)
        case 6:
            pro_id = int(input("Enter product id: "))
            new_price = int(input("Enter new price: "))
            query = ("update product_order_pdbc set price = %s where product_id = %s ")
            cur.execute(query,(new_price,pro_id))
            conn.commit()

            print("product price updated successfully")
        case 7:
            ord_id = int(input("Enter order id: "))
            new_status = input("enter new status")

            query = ("update customer_order_details_pdbc set order_status = %s where order_id = %s")
            cur.execute(query,(new_status,ord_id))
            conn.commit()

            print("order status updated successfully")
        
        case 8:
            ord_id = int(input("Enter order id: "))
            query = ("delete from customer_order_details_pdbc where order_id = %s")
            cur.execute(query,(ord_id,))
            conn.commit()

            print("order deleted successfully")
        case 9:
            query = (" select cop.cus_id,cop.cus_name,sum(codp.quantity*pop.price) as total from customer_order_pdbc cop inner join customer_order_details_pdbc codp on codp.customer_id = cop.cus_id inner join product_order_pdbc pop on pop.product_id = codp.product_id group by cop.cus_id,cop.cus_name order by cop.cus_id ;")
            cur.execute(query)
            result = cur.fetchall()
            for i in result:
                print(i)
        case 10:
            query = ("select pop.product_id,pop.product_name,pop.price from product_order_pdbc pop where price > (select avg(price) from product_order_pdbc);")
            cur.execute(query)
            result = cur.fetchall()
            for i in result:
                print(i)
        case 11:
            query = ("select cus_id,cus_name from customer_order_pdbc where cus_id in (select distinct customer_id distine from customer_order_details_pdbc)")
            cur.execute(query)
            result = cur.fetchall()
            for i in result:
                print(i)
        case 12:
            query = (" select cus_id,cus_name from customer_order_pdbc where cus_id not in (select distinct customer_id distine from customer_order_details_pdbc)")
            cur.execute(query)
            result = cur.fetchall()
            for i in result:
                print(i)
        case 13:
            break
        case _:
            print("invalid choice. Please try again")
            