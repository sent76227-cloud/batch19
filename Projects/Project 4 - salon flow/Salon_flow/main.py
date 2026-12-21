from service.customer_service import Customer_Service
from service.staff_service import StaffService
from service.service_service import ServiceService
from service.inventory_service import InventoryService
from service.appointment_service import AppointmentService
from service.billing_service import BillingService
from service.payment_service import PaymentService
from service.expense_service import ExpenseService
from service.report_service import ReportService
from database.database_connection import Database_Class


customer_service = Customer_Service()
staff_service = StaffService()
service_service = ServiceService()
inventory_service = InventoryService()
appointment_service = AppointmentService()
billing_service = BillingService()
payment_service = PaymentService()
expense_service = ExpenseService()
report_service = ReportService()


def print_rows(rows):
    if isinstance(rows, str):
        print(rows)
        return
    if not rows:
        print("No records found.")
        return
    
    if not isinstance(rows[0], dict):
        for row in rows:
            print(row)
        return

    columns = list(rows[0].keys())
    headings = [column.replace("_", " ").title() for column in columns]
    table_rows = []
    for row in rows:
        values = []
        for column in columns:
            value = row.get(column)
            if value is None:
                values.append("-")
            elif hasattr(value, "strftime"):
                values.append(value.strftime("%Y-%m-%d %H:%M"))
            else:
                values.append(str(value))
        table_rows.append(values)

    widths = []
    for index, heading in enumerate(headings):
        content_width = max(len(row[index]) for row in table_rows)
        widths.append(max(len(heading), content_width))

    separator = "+-" + "-+-".join("-" * width for width in widths) + "-+"
    print(separator)
    print("| " + " | ".join(
        heading.ljust(widths[index]) for index, heading in enumerate(headings)
    ) + " |")
    print(separator)
    for row in table_rows:
        print("| " + " | ".join(
            value.ljust(widths[index]) for index, value in enumerate(row)
        ) + " |")
    print(separator)











def customer_menu():
    while True:
        print("\n--- Customer Menu ---")
        print("1. Add customer")
        print("2. View customers")
        print("3. Update customer")
        print("4. Delete customer")
        print("5. Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            print(customer_service.insert_customer(
                input("Name: "), input("Phone: "), input("Email (optional): ")
            ))
        elif choice == "2":
            print_rows(customer_service.get_all_customers())
        elif choice == "3":
            print(customer_service.update_customer(
                input("Customer ID: "), input("Name: "),
                input("Phone: "), input("Email (optional): ")
            ))
        elif choice == "4":
            print(customer_service.delete_customer(input("Customer ID: ")))
        elif choice == "5":
            return
        else:
            print("Invalid choice.")










def staff_menu():
    while True:
        print("\n--- Staff Menu ---")
        print("1. Add staff")
        print("2. View staff")
        print("3. Update staff")
        print("4. Delete staff")
        print("5. Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            print(staff_service.add_staff(
                input("Name: "), input("Phone: "), input("Role: "),
                input("Commission percent: "), input("Joining date (YYYY-MM-DD): "),
                input("Status (ACTIVE): ") or "ACTIVE", input("Salary: ")
            ))
        elif choice == "2":
            print_rows(staff_service.get_all_staff())
        elif choice == "3":
            print(staff_service.update_staff(
                input("Staff ID: "), input("Name: "), input("Phone: "),
                input("Role: "), input("Commission percent: "),
                input("Joining date (YYYY-MM-DD): "),
                input("Status: "), input("Salary: ")
            ))
        elif choice == "4":
            print(staff_service.delete_staff(input("Staff ID: ")))
        elif choice == "5":
            return
        else:
            print("Invalid choice.")








def service_menu():
    while True:
        print("\n--- Service Menu ---")
        print("1. Add service")
        print("2. View services")
        print("3. Update service")
        print("4. Delete service")
        print("5. Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            print(service_service.add_service(
                input("Service name: "), input("Price: "),
                input("Duration minutes: "), input("Description (optional): "),
                input("Status (active): ") or "active"
            ))
        elif choice == "2":
            print_rows(service_service.get_all_services())
        elif choice == "3":
            print(service_service.update_service(
                input("Service ID: "), input("Service name: "),
                input("Price: "), input("Duration minutes: "),
                input("Description (optional): "), input("Status:")
            ))
        elif choice == "4":
            print(service_service.delete_service(input("Service ID: ")))
        elif choice == "5":
            return
        else:
            print("Invalid choice.")


def product_menu():
    while True:
        print("\n--- Product and Stock Menu ---")
        print("1. Add product")
        print("2. View products")
        print("3. Adjust stock")
        print("4. View low stock")
        print("5. Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            print(inventory_service.add_product(
                input("Product name: "), input("Purchase price: "),
                input("Selling price: "), input("Starting stock: ") or "0",
                input("Minimum stock: ") or "5",
                input("Status (active): ") or "active"
            ))
        elif choice == "2":
            print_rows(inventory_service.get_all_products())
        elif choice == "3":
            print(inventory_service.adjust_stock(
                input("Product ID: "), input("Quantity change (+ or -): ")
            ))
        elif choice == "4":
            print_rows(inventory_service.get_low_stock())
        elif choice == "5":
            return
        else:
            print("Invalid choice.")


def appointment_menu():
    while True:
        print("\n--- Appointment Menu ---")
        print("1. Book appointment")
        print("2. View appointments")
        print("3. View appointment details")
        print("4. Update status")
        print("5. Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            service_ids = input("Service IDs (comma separated): ").split(",")
            service_ids = [item.strip() for item in service_ids if item.strip()]
            print(appointment_service.add_appointment(
                input("Customer ID: "), input("Date (YYYY-MM-DD): "),
                input("Time (HH:MM): "), service_ids,
                input("Status (booked): ") or "booked", input("Notes (optional): ")
            ))
        elif choice == "2":
            print_rows(appointment_service.get_all_appointments())
        elif choice == "3":
            print_rows([appointment_service.get_appointment(input("Appointment ID: "))])
        elif choice == "4":
            print(appointment_service.update_status(
                input("Appointment ID: "),
                input("Status (booked/completed/cancelled/no_show): ")
            ))
        elif choice == "5":
            return
        else:
            print("Invalid choice.")


def billing_menu():
    while True:
        print("\n--- Billing and Payment Menu ---")
        print("1. Create bill")
        print("2. View bills")
        print("3. View bill details")
        print("4. Record payment")
        print("5. View payments")
        print("6. Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            print(billing_service.create_bill(
                input("Appointment ID: "), input("Customer ID: "),
                input("Discount: ") or "0", input("Tax: ") or "0"
            ))
        elif choice == "2":
            print_rows(billing_service.get_all_bills())
        elif choice == "3":
            print_rows([billing_service.get_bill(input("Bill ID: "))])
        elif choice == "4":
            print(payment_service.add_payment(
                input("Bill ID: "), input("Payment date (YYYY-MM-DD): "),
                input("Amount: "), input("Payment method: "),
                input("Notes (optional): ")
            ))
        elif choice == "5":
            print_rows(payment_service.get_all_payments())
        elif choice == "6":
            return
        else:
            print("Invalid choice.")


def expense_menu():
    while True:
        print("\n--- Expense Menu ---")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Update expense")
        print("4. Delete expense")
        print("5. Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            print(expense_service.add_expense(
                input("Expense date (YYYY-MM-DD): "), input("Category: "),
                input("Amount: "), input("Description (optional): "),
                input("Payment method (optional): ")
            ))
        elif choice == "2":
            print_rows(expense_service.get_all_expenses())
        elif choice == "3":
            print(expense_service.update_expense(
                input("Expense ID: "), input("Expense date (YYYY-MM-DD): "),
                input("Category: "), input("Amount: "),
                input("Description (optional): "), input("Payment method (optional): ")
            ))
        elif choice == "4":
            print(expense_service.delete_expense(input("Expense ID: ")))
        elif choice == "5":
            return
        else:
            print("Invalid choice.")


def report_menu():
    while True:
        print("\n--- Report Menu ---")
        print("1. Daily report")
        print("2. Monthly report")
        print("3. Top services")
        print("4. Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            print(report_service.daily_report(input("Date (YYYY-MM-DD): ")))
        elif choice == "2":
            print(report_service.monthly_report(
                input("Year: "), input("Month (1-12): ")
            ))
        elif choice == "3":
            print_rows(report_service.top_services())
        elif choice == "4":
            return
        else:
            print("Invalid choice.")


def main():
    print("Welcome to SalonFlow")
    try:
        connection = Database_Class().get_connection()
        connection.close()
    except ConnectionError as error:
        print("\nDatabase connection failed: " + str(error))
        print("Update your database settings, then run SalonFlow again.")
        return

    while True:
        print("\n========== Main Menu ==========")
        print("1. Customers")
        print("2. Staff")
        print("3. Services")
        print("4. Products and Stock")
        print("5. Appointments")
        print("6. Bills and Payments")
        print("7. Expenses")
        print("8. Reports")
        print("9. Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                customer_menu()
            elif choice == "2":
                staff_menu()
            elif choice == "3":
                service_menu()
            elif choice == "4":
                product_menu()
            elif choice == "5":
                appointment_menu()
            elif choice == "6":
                billing_menu()
            elif choice == "7":
                expense_menu()
            elif choice == "8":
                report_menu()
            elif choice == "9":
                print("Goodbye.")
                break
            else:
                print("Invalid choice.")
        except ConnectionError as error:
            print("\nDatabase connection failed: " + str(error))
            print("SalonFlow is closing. Check your database settings and restart.")
            break


if __name__ == "__main__":
    main()
