'''Q1. BOOK PURCHASE MANAGEMENT

Mohan is a librarian and wants to develop a small Python application to manage
book purchases. The system should ensure that a customer cannot purchase more
books than the quantity currently available.

Create a class named Book with the following attributes:

1. book_id       - String
2. book_title   - String
3. author_name  - String
4. price        - float
5. quantity     - int

Create a custom exception class named:

InvalidQuantityException

Requirements:

1. Create the Book class with the above attributes.

2. Create a custom exception InvalidQuantityException by inheriting from
   the built-in Exception class.

3. Create a method purchase(quantity).

4. If the requested purchase quantity is greater than the available quantity,
   raise InvalidQuantityException with the message:

   Quantity not available

5. If the purchase is successful, reduce the available quantity.

6. Display the remaining quantity.

7. Use try-except to handle the custom exception.

8. Quantity purchased must be a positive integer.

## Input:

Enter Book ID:
YCW2019

Enter Book Title:
You can win

Enter Author Name:
Shiv Khera

Enter Price:
245

Enter Available Quantity:
25

Enter Quantity to Purchase:
20

## Output:

Quantity Available : 5

## Test Case 2:

Input:
Book ID       : YCW2019
Book Title    : You can win
Author Name   : Shiv Khera
Price         : 245
Available Qty : 25
Purchase Qty  : 30

## Output:
InvalidQuantityException: Quantity not available

'''
class InvlaidQuantityException(Exception):
    pass

class Book:
    
    def __init__(self,book_id,book_title,author_name,price,quantity):
        self.book_id = book_id
        self.book_title = book_title
        self.author_name = author_name
        self.price = price
        self.quantity = quantity
    
    def purchase(self,purchase_qty):
        if self.quantity < 0:
            raise InvlaidQuantityException("Quanity must greater then zero" )
        if purchase_qty > self.quantity:
            raise  InvlaidQuantityException("Quantity not available: ")
        
        self.quantity = self.quantity - purchase_qty
        print("Quanity available : ",self.quantity)


book_id = input("Enter book id: ")
book_title = input("Enter book title: ")
author_name = input("Enter author name: ")
price = int(input("Enter price: "))
quantity = int(input("Enter quantity available: "))
purchase_qty =  int(input("Enter purchase qty "))

    

obj = Book(book_id,book_title,author_name,price,quantity)

try:
    obj.purchase(purchase_qty)
except InvlaidQuantityException as e:
    print("Invalid Quantity Exception", e)