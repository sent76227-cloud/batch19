from database_folder.database import database_class
from model_folder.model_file import Product_class
from dao_folder.dao_file import dao_class

dao = dao_class()
class Service_class:
    def add_product_service(self,product):

        if product.id < 0 :
            print("Please enter right id")
            return
        if product.price < 0:
            print("Please enter right price : ")
            return
        result = dao.add_prodcut(product)
        if result == 1:
            print("Prodcut updated successfully")
        else:
            print("Product not updated yet : ")

    def display_product(self):
        products = dao.get_product()
        for prodcut in products:
            print("ID : ",prodcut.id)
            print("Name: ",prodcut.name)
            print("Price: ",prodcut.price)

    def display_search_pro(self,product_id):
        serch_product = dao.get_product_info(product_id)
        print(serch_product)     

    def isupdate_service(self,product):
        print(product.name)
        print(product.id)
        print(product.price)
        if product.name.strip() == "":
            print("name should not blank: ")
            return
        affect =  dao.update_product(product)
        if affect > 0:
            print("Data update successfully : ")
        else:
            print("Data cann't update successfully : ")


    def delete_prduct_id_service(self,product_id):
       affect =  dao.delete_product(product_id)
       if affect > 0:
           print("Delete recode successfully : ")
       else:
           print("no recode found")