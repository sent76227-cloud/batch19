from colorama import Fore, Style, init

init(autoreset=True)

def add_teaching_skill(student):

    print(Fore.CYAN + "\n" + "=" * 45)
    print(Fore.YELLOW + "           ADD TEACHING SKILL")
    print(Fore.CYAN + "=" * 45)

    skills = [
        "Python",
        "JavaScript",
        "HTML",
        "CSS",
        "React",
        "SQL"
    ]

    for i in range(len(skills)):
        print(Fore.YELLOW + str(i + 1) + ". " + Fore.MAGENTA + skills[i])

    print(Fore.CYAN + "-" * 45)

    choice = input(Fore.WHITE + "Select the skill you can teach: ")

    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print(Fore.RED + "Invalid skill choice!")
        return

    skill_name = skills[int(choice) - 1]

    print(Fore.CYAN + "\n" + "-" * 45)
    print(Fore.YELLOW + "           SELECT SKILL LEVEL")
    print(Fore.CYAN + "-" * 45)

    print(Fore.YELLOW + "1. " + Fore.WHITE + "Beginner")
    print(Fore.YELLOW + "2. " + Fore.WHITE + "Intermediate")
    print(Fore.YELLOW + "3. " + Fore.WHITE + "Advanced")

    level_choice = input(Fore.WHITE + "\nEnter your choice: ")

    if level_choice == "1":
        level = "Beginner"

    elif level_choice == "2":
        level = "Intermediate"

    elif level_choice == "3":
        level = "Advanced"

    else:
        print(Fore.RED + "Invalid level choice!")
        return

    skill = {
        "name": skill_name,
        "level": level
    }

    student["teaching_skills"].append(skill)

    print(Fore.GREEN + "\n[+] Teaching skill added successfully!")
    print(Fore.WHITE + "Skill: " + Fore.MAGENTA + skill_name)
    print(Fore.WHITE + "Level: " + Fore.YELLOW + level)
    print(Fore.CYAN + "=" * 45)




def add_learning_skill(student):

    print("\n===== ADD LEARNING SKILL =====")
    skill_name = input("Enter skill you want to learn: ")
    student["learning_skills"].append(skill_name)

    print("Learning skill added successfully!")


def show_my_skills(student):

    print("\n===== MY SKILLS =====")
    print("\nSkills I Can Teach:")
    if len(student["teaching_skills"]) == 0:
        print("No teaching skills added.")
    else:
        for skill in student["teaching_skills"]:
            print("-", skill["name"], "(", skill["level"], ")")
    print("\nSkills I Want to Learn:")
    if len(student["learning_skills"]) == 0:
        print("No learning skills added.")
    else:
        for skill in student["learning_skills"]:
            print("-", skill)