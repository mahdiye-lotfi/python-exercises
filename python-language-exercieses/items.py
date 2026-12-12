
students = {
    "Ali": {"Math": 18, "Python": 20, "Database": 16},
    "Sara": {"Math": 19, "Python": 17, "Database": 20},
    "Reza": {"Math": 15, "Python": 18, "Database": 17}
}

for name, grades in students.items():
    total = 0

    for subject, grade in grades.items():
        total += grade

    average = total / len(grades)

    print(name, "Average:", average)
