import qrcode
import os
from colorama import Fore, init

init(autoreset=True)

def generate_student_qr(student):

    print(Fore.CYAN + "\n" + "=" * 50)
    print(Fore.YELLOW + "             GENERATE QR PROFILE")
    print(Fore.CYAN + "=" * 50)

    profile = "SKILLSWAP STUDENT PROFILE\n\n"
    profile = profile + "Student ID: " + student["id"] + "\n"
    profile = profile + "Name: " + student["name"] + "\n"
    profile = profile + "Email: " + student["email"] + "\n"
    profile = profile + "Course: " + student["course"] + "\n\n"

    profile = profile + "SKILLS I CAN TEACH:\n"

    if len(student["teaching_skills"]) == 0:

        profile = profile + "None\n"

    else:

        for skill in student["teaching_skills"]:

            profile = profile + skill["name"] + " - " + skill["level"] + "\n"

    profile = profile + "\nSKILLS I WANT TO LEARN:\n"

    if len(student["learning_skills"]) == 0:
        profile = profile + "None\n"
    else:

        for skill in student["learning_skills"]:

            profile = profile + skill + "\n"

    profile = profile + "\nVERIFIED SKILLS:\n"
    if len(student["verified_skills"]) == 0:
        profile = profile + "None\n"
    else:

        for skill in student["verified_skills"]:

            profile = profile + skill + "\n"

    os.makedirs("qr_codes", exist_ok=True)

    file_name = "qr_codes/" + student["id"] + "_profile.png"

    qr = qrcode.make(profile)

    qr.save(file_name)

    print(Fore.GREEN + "\nQR Code generated successfully!")
    print(Fore.WHITE + "Saved at: " + Fore.MAGENTA + file_name)