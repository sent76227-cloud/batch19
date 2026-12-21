from model_folder.model_file import Product_class
from service_folder.service_file import Service_class
sc = Service_class()
print("hello product world : ")

while True:
    print("1.Add product: ")
    print("2.Display product: ")
    print("3. Search product ")
    print("4. update product ")
    print("5. Delete product: ")
    choice = int(input("enter your choice: "))
    match (choice):
        case 1:
            id = int(input("Enter product id: "))
            name = input("Enter product name:  ")
            price = int(input("Enter product price: "))

            product = Product_class(id,name,price)
            sc.add_product_service(product)

        case 2:
            sc.display_product()
        case 3:
            product_id = int(input("Enter product id: "))
            sc.display_search_pro(product_id)
        case 4:
            product_id = int(input("Enter product id  "))
            new_name = input("Enter product name ")
            new_price = int(input("Enter new price: "))
            product = Product_class(product_id,new_name,new_price)
            sc.isupdate_service(product)
        case 5:
            
            prod_id = int(input("Enter product id "))
            sc.delete_prduct_id_service(prod_id)