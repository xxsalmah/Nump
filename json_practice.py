import json

# -----------------------------
# 1. Create student data
# -----------------------------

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


# -----------------------------
# 2. Save data to JSON
# -----------------------------

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

print("Students saved successfully! ✅")


# -----------------------------
# 3. Load data from JSON
# -----------------------------

with open("students.json", "r") as file:
    students = json.load(file)

print("\nStudents loaded successfully! ✅")


# -----------------------------
# 4. Display students
# -----------------------------

print("\n========== STUDENTS ==========")

for student in students:

    average = (student["math"] + student["python"]) / 2

    print("-----------------------------")
    print("Name:", student["name"])
    print("Age:", student["age"])
    print("Math:", student["math"])
    print("Python:", student["python"])
    print("Average:", round(average, 2))


# -----------------------------
# 5. Find the highest average
# -----------------------------

top_student = students[0]

for student in students:

    average = (student["math"] + student["python"]) / 2
    top_average = (
        top_student["math"] + top_student["python"]
    ) / 2

    if average > top_average:
        top_student = student


top_average = (
    top_student["math"] + top_student["python"]
) / 2


# -----------------------------
# 6. Display top student
# -----------------------------

print("\n========== TOP STUDENT ==========")
print("Name:", top_student["name"])
print("Average:", round(top_average, 2))