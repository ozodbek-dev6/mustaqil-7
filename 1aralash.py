def filter_students(students: list[dict]) -> list[str]:
    natija = filter(lambda x: x["score"] >= 70, students)

    ismlar = list(map(lambda x: x["name"].upper(), natija))

    return ismlar


students = [
    {"name": "Ali", "score": 65},
    {"name": "Vali", "score": 80},
    {"name": "Madina", "score": 72}
]

print(filter_students(students))