import numpy as np

marks = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [90, 95, 88],
    [55, 65, 70],
    [80, 85, 90]
])

print("Marks:")
print(marks)

print("\nShape:", marks.shape)

print("\nOverall average:", np.mean(marks))
print("Highest mark:", np.max(marks))
print("Lowest mark:", np.min(marks))

print("\nStudent averages:")
print(np.mean(marks, axis=1))

print("\nSubject averages:")
print(np.mean(marks, axis=0))