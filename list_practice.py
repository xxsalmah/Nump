"""
students = ["Ali", "Ahmed", "Salma", "Aisha"]

print(students)

print(students[0])
print(students[2])

students = ["Ali", "Ahmed", "Salma", "Aisha"]

for student in students:
    print(student)
"""

marks = [70, 85, 60, 90, 75]

print("========== STUDENT MARKS ==========")

for mark in marks:
    print(mark)

total = sum(marks)
average = total / len(marks)

print("===================================")
print("Total:", total)
print("Average:", average)
print("Highest:", max(marks))
print("Lowest:", min(marks))