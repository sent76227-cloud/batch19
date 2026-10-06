from abc import ABC, abstractmethod


# ============================================================
# ABSTRACT CLASS
# ============================================================

class Patient(ABC):

    def __init__(self, patient_id, patient_name, patient_age, days, medicine):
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


# ============================================================
# GENERAL PATIENT
# ============================================================

class GeneralPatient(Patient):

    def calculate_bill(self):

        self.consultation = 500
        self.room = 1000 * self.days

        self.total_bill = (
            self.consultation +
            self.room +
            self.medicine
        )

    def calculate_discount(self):

        self.discount = 0

    def calculate_final_amount(self):

        self.final_amount = self.total_bill - self.discount

    def generate_bill(self):

        self.calculate_bill()
        self.calculate_discount()
        self.calculate_final_amount()

        print("\n========================================")
        print("            PATIENT BILL")
        print("========================================")

        print("Patient ID       :", self.patient_id)
        print("Patient Name     :", self.patient_name)
        print("Patient Age      :", self.patient_age)
        print("Patient Type     : General")

        print("\nConsultation Fee :", f"Rs.{self.consultation:.2f}")
        print("Room Charges     :", f"Rs.{self.room:.2f}")
        print("Medicine Charges :", f"Rs.{self.medicine:.2f}")

        print("----------------------------------------")

        print("Total Hospital Bill :", f"Rs.{self.total_bill:.2f}")
        print("Discount            :", f"Rs.{self.discount:.2f}")
        print("Patient Payable     :", f"Rs.{self.final_amount:.2f}")

        print("\nBill Status         : GENERATED")

        print("========================================")


# ============================================================
# EMERGENCY PATIENT
# ============================================================

class EmergencyPatient(Patient):

    def calculate_bill(self):

        self.consultation = 1000
        self.emergency = 500
        self.room = 2000 * self.days

        self.total_bill = (
            self.consultation +
            self.emergency +
            self.room +
            self.medicine
        )

    def calculate_discount(self):

        self.discount = 0

    def calculate_final_amount(self):

        self.final_amount = self.total_bill - self.discount

    def generate_bill(self):

        self.calculate_bill()
        self.calculate_discount()
        self.calculate_final_amount()

        print("\n========================================")
        print("            PATIENT BILL")
        print("========================================")

        print("Patient ID       :", self.patient_id)
        print("Patient Name     :", self.patient_name)
        print("Patient Age      :", self.patient_age)
        print("Patient Type     : Emergency")

        print("\nConsultation Fee :", f"Rs.{self.consultation:.2f}")
        print("Emergency Charge :", f"Rs.{self.emergency:.2f}")
        print("Room Charges     :", f"Rs.{self.room:.2f}")
        print("Medicine Charges :", f"Rs.{self.medicine:.2f}")

        print("----------------------------------------")

        print("Total Hospital Bill :", f"Rs.{self.total_bill:.2f}")
        print("Discount            :", f"Rs.{self.discount:.2f}")
        print("Patient Payable     :", f"Rs.{self.final_amount:.2f}")

        print("\nBill Status         : GENERATED")

        print("========================================")


# ============================================================
# INSURANCE PATIENT
# ============================================================

class InsurancePatient(Patient):

    def calculate_bill(self):

        self.consultation = 800
        self.room = 1500 * self.days

        self.total_bill = (
            self.consultation +
            self.room +
            self.medicine
        )

    def calculate_discount(self):

        self.insurance_amount = self.total_bill * 70 / 100

    def calculate_final_amount(self):

        self.final_amount = self.total_bill - self.insurance_amount

    def generate_bill(self):

        self.calculate_bill()
        self.calculate_discount()
        self.calculate_final_amount()

        print("\n========================================")
        print("            PATIENT BILL")
        print("========================================")

        print("Patient ID       :", self.patient_id)
        print("Patient Name     :", self.patient_name)
        print("Patient Age      :", self.patient_age)
        print("Patient Type     : Insurance")

        print("\nConsultation Fee :", f"Rs.{self.consultation:.2f}")
        print("Room Charges     :", f"Rs.{self.room:.2f}")
        print("Medicine Charges :", f"Rs.{self.medicine:.2f}")

        print("----------------------------------------")

        print("Total Hospital Bill :", f"Rs.{self.total_bill:.2f}")

        print("\nInsurance Coverage  : 70%")
        print("Insurance Amount    :", f"Rs.{self.insurance_amount:.2f}")
        print("Patient Payable     :", f"Rs.{self.final_amount:.2f}")

        print("\nBill Status         : GENERATED")

        print("========================================")


# ============================================================
# CORPORATE PATIENT
# ============================================================

class CorporatePatient(Patient):

    def calculate_bill(self):

        self.consultation = 700
        self.room = 1200 * self.days

        self.total_bill = (
            self.consultation +
            self.room +
            self.medicine
        )

    def calculate_discount(self):

        self.discount = self.total_bill * 20 / 100

    def calculate_final_amount(self):

        self.final_amount = self.total_bill - self.discount

    def generate_bill(self):

        self.calculate_bill()
        self.calculate_discount()
        self.calculate_final_amount()

        print("\n========================================")
        print("            PATIENT BILL")
        print("========================================")

        print("Patient ID       :", self.patient_id)
        print("Patient Name     :", self.patient_name)
        print("Patient Age      :", self.patient_age)
        print("Patient Type     : Corporate")

        print("\nConsultation Fee :", f"Rs.{self.consultation:.2f}")
        print("Room Charges     :", f"Rs.{self.room:.2f}")
        print("Medicine Charges :", f"Rs.{self.medicine:.2f}")

        print("----------------------------------------")

        print("Total Hospital Bill :", f"Rs.{self.total_bill:.2f}")

        print("Corporate Discount  : 20%")
        print("Discount Amount     :", f"Rs.{self.discount:.2f}")
        print("Patient Payable     :", f"Rs.{self.final_amount:.2f}")

        print("\nBill Status         : GENERATED")

        print("========================================")


# ============================================================
# MAIN PROGRAM
# ============================================================

patients = {}


while True:

    print("""
========================================
    HOSPITAL MANAGEMENT SYSTEM
========================================

1. Register Patient
2. Generate Patient Bill
3. View Patient Bill
4. Exit

========================================
""")

    choice = input("Enter your choice: ")


    # ========================================================
    # OPTION 1 : REGISTER PATIENT
    # ========================================================

    if choice == "1":

        print("\n----------- REGISTER PATIENT -----------")

        patient_id = input("Enter Patient ID: ")
        patient_name = input("Enter Patient Name: ")
        patient_age = int(input("Enter Patient Age: "))

        print("""
Select Patient Type:

1. General Patient
2. Emergency Patient
3. Insurance Patient
4. Corporate Patient
""")

        patient_type = input("Enter Patient Type: ")

        days = int(input("Enter Number of Days: "))
        medicine = float(input("Enter Medicine Charge: "))


        # General Patient

        if patient_type == "1":

            patient = GeneralPatient(
                patient_id,
                patient_name,
                patient_age,
                days,
                medicine
            )


        # Emergency Patient

        elif patient_type == "2":

            patient = EmergencyPatient(
                patient_id,
                patient_name,
                patient_age,
                days,
                medicine
            )


        # Insurance Patient

        elif patient_type == "3":

            patient = InsurancePatient(
                patient_id,
                patient_name,
                patient_age,
                days,
                medicine
            )


        # Corporate Patient

        elif patient_type == "4":

            patient = CorporatePatient(
                patient_id,
                patient_name,
                patient_age,
                days,
                medicine
            )


        else:

            print("\nInvalid Patient Type!")
            continue


        # Store patient object in dictionary

        patients[patient_id] = patient

        print("\nPatient registered successfully!")


    # ========================================================
    # OPTION 2 : GENERATE PATIENT BILL
    # ========================================================

    elif choice == "2":

        print("\n----------- GENERATE PATIENT BILL -----------")

        patient_id = input("Enter Patient ID: ")


        if patient_id in patients:

            patient = patients[patient_id]

            patient.generate_bill()

        else:

            print("\nPatient record not found.")


    # ========================================================
    # OPTION 3 : VIEW PATIENT BILL
    # ========================================================

    elif choice == "3":

        print("\n----------- VIEW PATIENT BILL -----------")

        patient_id = input("Enter Patient ID: ")


        if patient_id in patients:

            patient = patients[patient_id]

            patient.generate_bill()

        else:

            print("\nPatient record not found.")


    # ========================================================
    # OPTION 4 : EXIT
    # ========================================================

    elif choice == "4":

        print("\nThank you for using Hospital Management System.")
        break


    # ========================================================
    # INVALID CHOICE
    # ========================================================

    else:

        print("\nInvalid choice! Please try again.")