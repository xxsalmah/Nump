students = [
    {
        "name": "Ali",
        "age": 20,
        "math": 75,
        "python": 80
    },
    {
        "name": "Ahmed",
        "age": 21,
        "math": 90,
        "python": 85
    },
    {
        "name": "Aisha",
        "age": 19,
        "math": 65,
        "python": 70
    }
]


with open("students.txt", "w") as file:

    for student in students:
        average = (student["math"] + student["python"]) / 2

        file.write(f"Name: {student['name']}\n")
        file.write(f"Age: {student['age']}\n")
        file.write(f"Math: {student['math']}\n")
        file.write(f"Python: {student['python']}\n")
        file.write(f"Average: {average}\n")
        file.write("----------------------\n")