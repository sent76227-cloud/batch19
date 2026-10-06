import os
from colorama import Fore, Style, init

from data import load_students, save_students
from student import register_student, view_all_students, search_student,update_student ,delete_student,view_my_profile
from skills import add_teaching_skill , add_learning_skill,show_my_skills
from assessment import take_assessment
from matching import find_matches
from exchange import send_exchange_request, view_requests, respond_to_request
from search import search_by_name,search_by_skill
from qr_profile import generate_student_qr
from demo_data import add_demo_students


init(autoreset=True)
DATA_FILE = os.path.join("data", "students.json")



def banner():
    print(Fore.CYAN + "=" * 55)
    print(Fore.YELLOW + "              SKILLSWAP")
    print(Fore.WHITE + "        Student Skill Exchange Platform")
    print(Fore.GREEN + "         • Learn • Teach • Exchange")
    print(Fore.CYAN + "=" * 55)


def find_student(students, student_id):
    for student in students:

        if student["id"] == student_id:
            return student
    return None



def matching_menu(students):
    print(Fore.CYAN + "\n===== FIND SKILL MATCHES =====")
    student_id = input(Fore.WHITE + "Enter your Student ID: ")

    student = find_student(students, student_id)

    if not student:
        print(Fore.RED + "Student not found!")
        return

    matches = find_matches(student, students)

    if len(matches) == 0:

        print(Fore.YELLOW + "\nNo skill match found.")
        print(Fore.WHITE + "No student is currently teaching the skill you want to learn.")

        return

    print(Fore.GREEN + "\n===== MATCHES FOUND =====")
    for match in matches:

        print(Fore.CYAN + "\nStudent ID: " + Fore.WHITE + match["id"])
        print(Fore.CYAN + "Student Name: " + Fore.WHITE + match["name"])
        print(Fore.CYAN + "Skill Match: " + Fore.GREEN + match["skill"])
        print(Fore.CYAN + "Skill Level: " + Fore.YELLOW + match["level"])

        print(Fore.CYAN + "-" * 35)






def main():

    students = load_students(DATA_FILE)

    while True:
        
        banner()
        print("1. Student Management")
        print("2. Manage My Skills")
        print("3. Skill Assessment")
        print("4. Find Skill Exchange Matches")
        print("5. Exchange Requests")
        print("6. Search Students")
        print("7. View my profile")
        print("8 Generate Profile QR")
        print("9.Add Demo Student")
        print("10. Exit")

        choice = input("Enter choice: ")

        match choice:

            case "1":
                print("\n===== STUDENT MANAGEMENT =====")
                print("1. Register Student")
                print("2. View All Students")
                print("3. Search Student")
                print("4. Update Student")
                print("5. Delete Student")
                print("6. Back")
                
                choice = input("Enter choice: ")

                if choice == "1":
                    
                    student = register_student(students)
                    students.append(student)
                    save_students(DATA_FILE, students)
                    print(Fore.GREEN + "Student registered successfully!")

                elif choice == "2":
                    
                    view_all_students(students)

                elif choice == "3":
                    
                    search_student(students)

                elif choice == "4":
                    
                    student_id = input("Enter Student ID: ")
                    student = None
                    for s in students:
                        if s["id"] == student_id:
                            student = s
                            break
                    if student:
                        update_student(student)
                        save_students(DATA_FILE, students)
                    else:
                        print(Fore.RED + "Student not found!")
                
                elif choice == "5":

                    student_id = input("Enter Student ID: ")
                    student = None
                    for s in students:
                        if s["id"] == student_id:
                            student = s
                            break
                    if student:
                        result = delete_student(student)
                
                        if result == True:
                            students.remove(student)
                            save_students(DATA_FILE, students)
                            print("Student deleted successfully!")
                
                        else:
                            print("Delete cancelled.")
                
                    else:
                        print("Student not found.")
                elif choice == "6":
                    break

            case "2":
                student_id = input("Enter your Student ID: ")

                student = find_student(students, student_id)
                if student:
                    
                    print("\n===== MANAGE MY SKILLS =====")
                    print("1. Add Teaching Skill")
                    print("2. Add Learning Skill")
                    print("3. Show My Skills")
                    print("4. Back")
            
                    choice = input("Enter choice: ")
            
                    if choice == "1":
            
                        add_teaching_skill(student)
            
                        save_students(DATA_FILE, students)
            
                    elif choice == "2":
                        add_learning_skill(student)
                        save_students(DATA_FILE, students)
                    elif choice == "3":
                        show_my_skills(student)
                    elif choice == "4":
                        break
                    else:
                        print("Invalid choice!")
            
                else:
                    print("Student not found!")

            case "3":
                student_id = input("Enter your Student ID: ")
            
                student = find_student(students, student_id)
            
                if student:
            
                    take_assessment(student)
            
                    save_students(DATA_FILE, students)
            
                else:
            
                    print("Student not found!")

    
            case "4":
                print("Skill Matching")
                matching_menu(students)

            case "5":

                    student_id = input("Enter your Student ID: ")
                
                    student = find_student(students, student_id)
                
                    if student:
                
                        while True:
                
                            print("1. Send Exchange Request")
                            print("2. View My Requests")
                            print("3. Respond to Request")
                            print("4. Back")
                
                            choice = input("Enter choice: ")
                
                            if choice == "1":
                
                                partner_id = input("Enter Partner Student ID: ")
                
                                partner = find_student(students, partner_id)
                
                                if partner:
                                    send_exchange_request(student, partner)
                
                                    save_students(DATA_FILE, students)
                                else:
                                    print("Partner student not found!")
                            elif choice == "2":
                                view_requests(student)
                            elif choice == "3":
                                    respond_to_request(student)
                                    save_students(DATA_FILE, students)
                
                            elif choice == "4":
                                break
                
                            else:
                
                                print("Invalid choice!")
                
                    else:
                
                        print("Student not found!")
            case "6":
                while True:
                    print()
                    print(Fore.CYAN + "===== SEARCH STUDENTS =====")
                    print(Fore.YELLOW + "1. Search by Student Name")
                    print(Fore.YELLOW + "2. Search by Skill")
                    print(Fore.YELLOW + "3. Back")
            
                    choice = input(Fore.WHITE + "Enter choice: ")
            
                    if choice == "1":
            
                        search_by_name(students)
            
                    elif choice == "2":
                    
                        search_by_skill(students)
            
                    elif choice == "3":
            
                        break
            
                    else:
            
                        print(Fore.RED + "Invalid choice!")

            case "7":
                print(Fore.GREEN + "View My profile: ")
                student_id = input("Enter your Student ID: ")
                student = find_student(students, student_id)
                if student:
                    view_my_profile(student)
                else:
                    print(Fore.RED + "Student not found!")



                

            case "8":
                student_id = input("Enter your Student ID: ")
                student = find_student(students, student_id)
                if student:
            
                    generate_student_qr(student)    
                else:
            
                    print(Fore.RED + "Student not found!")

            case "9":
                add_demo_students(students)
                save_students(DATA_FILE, students)
                print(Fore.GREEN + "Demo students saved successfully!")

            case "10":
                break
            
            case _:
                print("Invalid choice!")


if __name__ == "__main__":
    main()