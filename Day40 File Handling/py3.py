'''
3. Online Shopping Order History

An e-commerce company maintains order information in orders.txt.

Each order contains:

OrderID,CustomerName,Product,Quantity,Price
Task

Write a program to:

Accept order details.
Store them in the file.
Read the file.
Calculate total amount for each order.
Display the order having the highest total amount.

Formula:

Total Amount = Quantity × Price
Sample Input
Enter number of orders: 3

O101,Rahul,Laptop,1,55000
O102,Priya,Mouse,3,800
O103,Amit,Keyboard,2,1500
Expected Output
Order Details
--------------------------------
O101 Rahul Laptop   Quantity: 1 Total: 55000
O102 Priya Mouse    Quantity: 3 Total: 2400
O103 Amit Keyboard  Quantity: 2 Total: 3000

Highest Order:
Order ID: O101
Customer: Rahul
Total Amount: 55000
================
'''
with open('orders.txt','w') as f:
    order = int(input("Enter number of order: "))
    for i in range(order):
        OrderID = int(input("Enter Order ID: "))
        CustomerName = input("Enter coustomer name: ")
        Product =  input("Enter product name: ")
        Quantity = int(input("Enter Quantity: "))
        Price = int(input("Enter price: "))

        f.write(str(OrderID) + " " + CustomerName + " " + Product + " " + str(Quantity) + " " + str(Price) + "\n")


total_amount = 0
highest_ord = -1
ind = -1
print()
print()
with open('orders.txt','r') as f:
    data = f.readlines()
    for i in data:
        words = i.split()
        total_amount =  int(words[3]) *  int(words[4])
        print(f''' {words[0]}  {words[1]} {words[2]}  Quantity: {words[3]} Total: {total_amount} \n''')





        
        if highest_ord < total_amount:
            ind = ind+1
            highest_ord = total_amount
print("Highest Order: ")

print(data[ind])       
    
    







