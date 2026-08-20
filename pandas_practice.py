import pandas as pd

data = {
    "Hours Studied": [1, 2, 3, 4, 5, 6, 7, 8],
    "Attendance": [60, 65, 70, 75, 80, 85, 90, 95],
    "Exam Score": [45, 52, 61, 68, 76, 82, 88, 94]
}

df = pd.DataFrame(data)

print(df)