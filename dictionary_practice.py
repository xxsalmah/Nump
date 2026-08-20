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


for student in students:
    average = (student["math"] + student["python"]) / 2

    print("Name:", student["name"])
    print("Age:", student["age"])
    print("Math:", student["math"])
    print("Python:", student["python"])
    print("Average:", average)
    print("------------------------")