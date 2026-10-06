from colorama import Fore, Style, init

init(autoreset=True)


def search_by_name(students):

    print(Fore.CYAN + "\n" + "=" * 45)
    print(Fore.YELLOW + "             SEARCH BY NAME")
    print(Fore.CYAN + "=" * 45)

    name = input(Fore.WHITE + "Enter student name: ")

    found = False

    for student in students:

        if student["name"].lower() == name.lower():

            print(Fore.GREEN + "\nStudent Found!")

            print(Fore.WHITE + "Student ID: " + Fore.CYAN + student["id"])
            print(Fore.WHITE + "Name: " + Fore.CYAN + student["name"])
            print(Fore.WHITE + "Email: " + Fore.CYAN + student["email"])
            print(Fore.WHITE + "Course: " + Fore.CYAN + student["course"])

            found = True

    if found == False:

        print(Fore.RED + "\nStudent not found.")


def search_by_skill(students):

    print(Fore.CYAN + "\n" + "=" * 50)
    print(Fore.YELLOW + "              SEARCH BY SKILL")
    print(Fore.CYAN + "=" * 50)

    skill_name = input(Fore.WHITE + "Enter skill: ")

    found = False

    print(Fore.GREEN + "\n===== STUDENTS FOUND =====")

    for student in students:

        for skill in student["teaching_skills"]:

            if skill["name"].lower() == skill_name.lower():

                print(Fore.CYAN + "\nStudent ID: " + Fore.WHITE + student["id"])
                print(Fore.CYAN + "Name: " + Fore.WHITE + student["name"])
                print(Fore.CYAN + "Skill: " + Fore.MAGENTA + skill["name"])
                print(Fore.CYAN + "Level: " + Fore.YELLOW + skill["level"])

                print(Fore.CYAN + "-" * 35)

                found = True

    if found == False:

        print(Fore.RED + "\nNo student found with this skill.")