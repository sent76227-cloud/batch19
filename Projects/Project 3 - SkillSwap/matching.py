def find_matches(student, students):

    matches = []

    for other in students:

        if other["id"] == student["id"]:
            continue

        for learning_skill in student["learning_skills"]:

            for teaching_skill in other["teaching_skills"]:

                if learning_skill.lower() == teaching_skill["name"].lower():

                    match = {
                        "id": other["id"],
                        "name": other["name"],
                        "skill": learning_skill,
                        "level": teaching_skill["level"]
                    }

                    matches.append(match)

    return matches