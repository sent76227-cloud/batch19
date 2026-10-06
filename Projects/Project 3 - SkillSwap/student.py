from colorama import Fore, Style, init

init(autoreset=True)

def register_student(students):


    print("\n===== REGISTER STUDENT =====")

    student_id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    email = input("Enter Email: ")
    course = input("Enter Course: ")

    student = {
        "id": student_id,
        "name": name,
        "email": email,
        "course": course,
        "teaching_skills": [],
        "learning_skills": [],
        "verified_skills": [],
        "matches": [],
        "requests": [],
        "history": []
    }

    return student

def view_all_students(students):

    print("\n===== ALL STUDENTS =====")

    if len(students) == 0:
        print("No students registered.")
        return

    for student in students:

        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Email:", student["email"])
        print("Course:", student["course"])
        print("-" * 30)


def search_student(students):

    print("\n===== SEARCH STUDENT =====")

    search = input("Enter Student ID or Name: ")

    found = False

    for student in students:

        if student["id"] == search or student["name"].lower() == search.lower():

            print("\nStudent Found!")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Email:", student["email"])
            print("Course:", student["course"])

            found = True
            break

    if found == False:
        print("Student not found.")


def update_student(student):

    print("\n===== UPDATE STUDENT =====")

    print("Current Name:", student["name"])
    new_name = input("Enter New Name: ")

    print("Current Email:", student["email"])
    new_email = input("Enter New Email: ")

    print("Current Course:", student["course"])
    new_course = input("Enter New Course: ")

    student["name"] = new_name
    student["email"] = new_email
    student["course"] = new_course

    print("Student updated successfully!")


def delete_student(student):

    print("\n===== DELETE STUDENT =====")

    print("Student ID:", student["id"])
    print("Student Name:", student["name"])

    choice = input("Do you want to delete this student? (yes/no): ")

    if choice.lower() == "yes":
        return True
    else:
        return False

def view_my_profile(student):

    print(Fore.CYAN + "\n" + "=" * 50)
    print(Fore.YELLOW + "                 MY PROFILE")
    print(Fore.CYAN + "=" * 50)

    print(Fore.WHITE + "Student ID: " + Fore.CYAN + student["id"])
    print(Fore.WHITE + "Name: " + Fore.CYAN + student["name"])
    print(Fore.WHITE + "Email: " + Fore.CYAN + student["email"])
    print(Fore.WHITE + "Course: " + Fore.CYAN + student["course"])

    print(Fore.GREEN + "\n===== SKILLS I CAN TEACH =====")

    if len(student["teaching_skills"]) == 0:

        print(Fore.YELLOW + "No teaching skills added.")

    else:

        for skill in student["teaching_skills"]:

            print(
                Fore.MAGENTA + skill["name"] +
                Fore.WHITE + " | Level: " +
                Fore.YELLOW + skill["level"]
            )

    print(Fore.GREEN + "\n===== SKILLS I WANT TO LEARN =====")

    if len(student["learning_skills"]) == 0:

        print(Fore.YELLOW + "No learning skills added.")

    else:

        for skill in student["learning_skills"]:

            print(Fore.MAGENTA + skill)

    print(Fore.GREEN + "\n===== VERIFIED SKILLS =====")

    if len(student["verified_skills"]) == 0:

        print(Fore.YELLOW + "No verified skills.")

    else:

        for skill in student["verified_skills"]:

            print(Fore.GREEN + "✓ " + skill)

    print(Fore.CYAN + "=" * 50)