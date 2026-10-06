def add_demo_students(students):

    demo_students = [

        {
            "id": "101",
            "name": "Rahul",
            "email": "rahul@gmail.com",
            "course": "CSE",

            "teaching_skills": [
                {
                    "name": "Python",
                    "level": "Advanced"
                },
                {
                    "name": "HTML",
                    "level": "Intermediate"
                }
            ],

            "learning_skills": [
                "React",
                "SQL"
            ],

            "verified_skills": [
                "Python"
            ],

            "matches": [],
            "requests": [],
            "history": []
        },

        {
            "id": "102",
            "name": "Amit",
            "email": "amit@gmail.com",
            "course": "CSE",

            "teaching_skills": [
                {
                    "name": "React",
                    "level": "Intermediate"
                },
                {
                    "name": "JavaScript",
                    "level": "Advanced"
                }
            ],

            "learning_skills": [
                "Python",
                "HTML"
            ],

            "verified_skills": [
                "JavaScript"
            ],

            "matches": [],
            "requests": [],
            "history": []
        },

        {
            "id": "103",
            "name": "Priya",
            "email": "priya@gmail.com",
            "course": "CSE",

            "teaching_skills": [
                {
                    "name": "SQL",
                    "level": "Advanced"
                },
                {
                    "name": "Python",
                    "level": "Intermediate"
                }
            ],

            "learning_skills": [
                "React",
                "CSS"
            ],

            "verified_skills": [
                "SQL"
            ],

            "matches": [],
            "requests": [],
            "history": []
        },

        {
            "id": "104",
            "name": "Neha",
            "email": "neha@gmail.com",
            "course": "IT",

            "teaching_skills": [
                {
                    "name": "CSS",
                    "level": "Beginner"
                },
                {
                    "name": "HTML",
                    "level": "Advanced"
                }
            ],

            "learning_skills": [
                "Python",
                "JavaScript"
            ],

            "verified_skills": [],

            "matches": [],
            "requests": [],
            "history": []
        }
    ]

    for student in demo_students:

        students.append(student)

    print("Demo students added successfully!")