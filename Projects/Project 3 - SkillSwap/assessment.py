def take_assessment(student):

    print("\n===== SKILL ASSESSMENT =====")

    print("1. Python")
    print("2. JavaScript")
    print("3. Back")

    choice = input("Select skill for assessment: ")
    if choice == "1":
        python_test(student)
    elif choice == "2":
        javascript_test(student)

    elif choice == "3":
        print("Going back...")
    else:
        print("Invalid choice!")




def python_test(student):

    print("\n===== PYTHON ASSESSMENT =====")

    score = 0

    print("\nQuestion 1:")
    print("Which keyword is used to define a function?")
    print("1. function")
    print("2. def")
    print("3. func")

    answer = input("Enter answer: ")

    if answer == "2":
        score = score + 1

    print("\nQuestion 2:")
    print("Which data type stores multiple values?")
    print("1. list")
    print("2. string")
    print("3. integer")

    answer = input("Enter answer: ")

    if answer == "1":
        score = score + 1

    print("\nQuestion 3:")
    print("Which symbol starts a comment in Python?")
    print("1. //")
    print("2. #")
    print("3. /*")

    answer = input("Enter answer: ")
    if answer == "2":
        score = score + 1
    print("\nYour Score:", score, "/ 3")

    if score == 3:
        print("Excellent! Python skill verified.")

        if "Python" not in student["verified_skills"]:
            student["verified_skills"].append("Python")

    elif score == 2:
        print("Good! You have basic knowledge of Python.")
    else:
        print("You need more practice in Python.")


def javascript_test(student):

    print("\n===== JAVASCRIPT ASSESSMENT =====")
    score = 0

    print("\nQuestion 1:")
    print("Which keyword can be used to declare a variable?")
    print("1. let")
    print("2. print")
    print("3. input")

    answer = input("Enter answer: ")

    if answer == "1":
        score = score + 1

    print("\nQuestion 2:")
    print("Which symbol is used for comments in JavaScript?")
    print("1. #")
    print("2. //")
    print("3. **")

    answer = input("Enter answer: ")

    if answer == "2":
        score = score + 1

    print("\nQuestion 3:")
    print("Which language is JavaScript?")
    print("1. Programming language")
    print("2. Database")
    print("3. Operating system")

    answer = input("Enter answer: ")

    if answer == "1":
        score = score + 1

    print("\nYour Score:", score, "/ 3")

    if score == 3:

        print("Excellent! JavaScript skill verified.")

        if "JavaScript" not in student["verified_skills"]:
            student["verified_skills"].append("JavaScript")

    elif score == 2:

        print("Good! You have basic knowledge of JavaScript.")

    else:

        print("You need more practice in JavaScript.")