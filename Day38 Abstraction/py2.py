'''

============================================================
QUESTION 2: HOSPITAL PATIENT BILLING SYSTEM
============================================================

Develop a MENU-DRIVEN Hospital Patient Billing System.

The hospital treats different categories of patients:

1. General Patient
2. Emergency Patient
3. Insurance Patient
4. Corporate Patient

Every patient must perform common operations such as:

calculate_bill()
calculate_discount()
calculate_final_amount()
generate_bill()

However, the calculation rules are different for each type
of patient.

Therefore, use ABSTRACTION to design the system.

------------------------------------------------------------
ABSTRACT CLASS:
------------------------------------------------------------

Create an abstract class:

Patient

It should contain appropriate abstract methods required for
billing.

Create the following child classes:

1. GeneralPatient
2. EmergencyPatient
3. InsurancePatient
4. CorporatePatient

------------------------------------------------------------
MAIN MENU:
------------------------------------------------------------

========================================
    HOSPITAL MANAGEMENT SYSTEM
========================================

1. Register Patient
2. Generate Patient Bill
3. View Patient Bill
4. Exit

Enter your choice:

------------------------------------------------------------
OPTION 1: REGISTER PATIENT
------------------------------------------------------------

Input:

Patient ID
Patient Name
Patient Age

Then display:

1. General Patient
2. Emergency Patient
3. Insurance Patient
4. Corporate Patient

Enter patient type:

------------------------------------------------------------
GENERAL PATIENT:
------------------------------------------------------------

Consultation Fee : Rs.500
Room Charge       : Rs.1000 per day
Medicine Charge   : Actual amount
Discount          : No discount

Input:

Number of Days
Medicine Charge

------------------------------------------------------------
EMERGENCY PATIENT:
------------------------------------------------------------

Consultation Fee : Rs.1000
Emergency Charge : Rs.500
Room Charge       : Rs.2000 per day
Medicine Charge   : Actual amount
Discount          : No discount

Input:

Number of Days
Medicine Charge

------------------------------------------------------------
INSURANCE PATIENT:
------------------------------------------------------------

Consultation Fee : Rs.800
Room Charge       : Rs.1500 per day
Medicine Charge   : Actual amount

Insurance covers 70% of the total hospital bill.

Patient pays remaining 30%.

Input:

Number of Days
Medicine Charge

------------------------------------------------------------
CORPORATE PATIENT:
------------------------------------------------------------

Consultation Fee : Rs.700
Room Charge       : Rs.1200 per day
Medicine Charge   : Actual amount

Corporate Discount = 20%

Input:

Number of Days
Medicine Charge

------------------------------------------------------------
SAMPLE INPUT:
------------------------------------------------------------

Enter Patient ID: P1025
Enter Patient Name: Rajesh
Enter Patient Age: 42

Select Patient Type:

1. General
2. Emergency
3. Insurance
4. Corporate

Enter choice: 3

Enter Number of Days: 4
Enter Medicine Charge: 3500

------------------------------------------------------------
EXPECTED OUTPUT:
------------------------------------------------------------

========================================
            PATIENT BILL
========================================

Patient ID       : P1025
Patient Name     : Rajesh
Patient Age      : 42
Patient Type     : Insurance

Consultation Fee : Rs.800.00
Room Charges     : Rs.6000.00
Medicine Charges : Rs.3500.00

----------------------------------------

Total Hospital Bill : Rs.10300.00

Insurance Coverage  : 70%
Insurance Amount    : Rs.7210.00

Patient Payable     : Rs.3090.00

Bill Status         : GENERATED

========================================

------------------------------------------------------------
OPTION 2: GENERATE PATIENT BILL
------------------------------------------------------------

Ask:

Enter Patient ID:

If patient exists, generate and display the bill according
to the patient's type.

The calculation must be performed by the appropriate child
class.

------------------------------------------------------------
OPTION 3: VIEW PATIENT BILL
------------------------------------------------------------

Ask:

Enter Patient ID:

Display the complete patient bill.

If patient does not exist:

Patient record not found.

------------------------------------------------------------
OPTION 4:
------------------------------------------------------------

Display:

Thank you for using Hospital Management System.'''

from abc import ABC , abstractmethod
patients = {}
class Patient:
    def __init__(self,patient_id,patient_name,patient_age,days,medicine):
        self.patient_id = patient_id
        self.patient_name = patient_name
        self.patient_age = patient_age
        self.days = days
        self.medicine = medicine
    @abstractmethod
    def calculate_bill(self):
        pass

    @abstractmethod
    def calculate_discount(self):
        pass
    @abstractmethod
    def calculate_final_amount(self):
        pass
    @abstractmethod
    def generate_bill(self):
        pass    

class GeneralPatient(Patient):
    def calculate_bill(self):
        self.consultation_fee = 500
        self.room_charge = 1000 * self.days
        self.total_bill = (
            self.consultation_fee + self.room_charge + self.medicine)
        
    
    def calculate_discount(self):
        self.calculate_discount  =  0 
    def calculate_final_amount(self):
        self.final_bill = self.total_bill - self.calculate_discount
    def generate_bill(self):
        print(f'''========================================
            PATIENT BILL
========================================
{self.calculate_bill()}
{self.calculate_discount()}
{self.calculate_final_amount()}

Patient ID : {self.patient_id}
Patient Name: {self.patient_name}
Patient Age: {self.patient_age}
Patient Type: General

Coonsultation Fee: {self.consultation_fee}
Room Charges: {self.room_charge}
Medicine Charges: {self.medicine}

-----------------------------------------------------

Total Hospital Bill: {self.total_bill}
Discount: {self.calculate_discount}
Patient Payable: {self.final_bill}


Bill Status : Generated


=============================================================================

''')
class EmergencyPatient(Patient):
    def calculate_bill(self):
        self.consultation_fee = 1000
        self.emergency_charge = 500
        self.room_charge = 2000* self.days
        
        
        self.total_bill = (
            self.consultation_fee + self.emergency_charge + self.room_charge + self.total_bill
            )
    def calculate_discount(self):
        self.calculate_discount = 0
    def calculate_final_amount(self):
        self.final_bill = self.total_bill - self.calculate_discount
    def generate_bill(self):
        print(f'''======================================
            patient Bill
=================================================
{self.calculate_bill()}
{self.calculate_discount()}
{self.calculate_final_amount()}

Patient Id : {self.patient_id}
Patient Name: {self.patient_name}
Patient Age: {self.patient_age}


consultation fee : {self.consultation_fee}
Emergency Charges: {self.emergency_charge}
Room Charges: {self.room_charge}

---------------------------------------------------------------

Total Hospital Bill : {self.total_bill}
Discount: {self.calculate_discount}
Patient Payable : {self.final_bill} 


Bill status : Generated
''')

class InsurancePatient(Patient):
    def calculate_bill(self):
        self.consultation_fee = 800
        self.room_charge = 1500 * self.days
        self.medicine_charges = (
            self.consultation_fee  + self.room_charge+ self.medicine)



    
    def calculate_discount(self):
        self.discount = self.medicine_charges*0.7
    def calculate_final_amount(self):
        self.final = self.medicine_charges - self.discount
    def generate_bill(self):
        self.calculate_bill()
        self.calculate_discount()
        self.calculate_final_amount()
        print(f'''------------------------------------------------------------
INSURANCE PATIENT:
------------------------------------------------------------


Patient ID       : {self.patient_id}
Patient Name     : {self.patient_name}
Patient Age      : {self.patient_age}
Patient Type     : Insurance

Consultation Fee : {self.consultation_fee}
Room Charge      : {self.room_charge}
Medicine Charge  : {self.medicine}

---------------------------------------------------------------

Total Hospital Bill : {self.medicine_charges}

Insurance Coverage  : 70%
Insurance Amount    : {self.discount}

Patient Payable    : {self.final}

Bill Status        : Gernated 

''')


class CorporatePatient(Patient):
        def calculate_bill(self):
            self.consultation_fee = 700
            self.room_charge = 1200 * self.days
            self.medicine_charges = (

                self.consultation_fee  +
                self.room_charge)



    
        def calculate_discount(self):
            self.discount = self.medicine_charges*(20//100)
        def calculate_final_amount(self):
            self.final = self.medicine - self.discount
        def generate_bill(self):
            print(f'''------------------------------------------------------------
INSURANCE PATIENT:
------------------------------------------------------------
{self.calculate_bill()}
{self.calculate_discount()}
{self.calculate_final_amount()}
{self.generate_bill()}
Patient ID : {self.patient_id}
Patient Name: {self.patient_name}
Patient Age: {self.patient_age}
Patient Type: Corporate Patient




Consultation Fee : {self.consultation_fee}
Room Charge: {self.room_charge}
Medicine Charge: {self.medicine_charges}

---------------------------------------------------------------


Total Hospital Bill : {self.final}

Insurance Coverage : 20%
Insurance Amount : {self.discount}

Patient Payable ": {self.final}

Bill Status : Gernated 

''')


while True:
    print(f'''========================================
    HOSPITAL MANAGEMENT SYSTEM
========================================

1. Register Patient
2. Generate Patient Bill
3. View Patient Bill
4. Exit ''')
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            patient_id = int(input("Ener patient id: "))
            patient_name = input("Enter patient name : ")
            patient_age = int(input("Enter patient age: "))

            print("Select Patient Type: ")

            print(f'''1. General Patient
2. Emergency Patient
3. Insurance Patient
4. Corporate Patient''')

            choice = input("Enter patient type: ")
            if choice == "1":
                print("General patient: ")

                days = int(input("Enter number of days: "))
                medicine = int(input("Enter medicine charge: "))
                

                patient = GeneralPatient(patient_id,patient_name,patient_age,days,medicine)
            elif choice == "2":
                print("Emergency patient: ")
                
                days = int(input("Enter number of days: "))
                medicine = int(input("Enter medicine charge: "))

                patient = EmergencyPatient(patient_id,patient_name,patient_age,days,medicine)
            elif choice == "3":
                print("Insurance Patient: ")
                
                days = int(input("Enter number of days: "))
                medicine = int(input("Enter medicine charge: "))       

                patient = InsurancePatient(patient_id,patient_name,patient_age,days,medicine)        
            elif choice == "4":
                print("Corporate Patient: ")
                
                days = int(input("Enter number of days: "))
                medicine = int(input("Enter medicine charge: "))

                patient = CorporatePatient(patient_id,patient_name,patient_age,days,medicine)


            patients[patient_id ] = patient

        case 2 :
            print("---------------------Generate Patient bill--------------------------- ")

            patient_id = int(input("Enter patient Id: "))

            if patient_id in patients:
                patient = patients[patient_id]

                patient.generate_bill()
            else:
                print("Patient record not found: ")
            