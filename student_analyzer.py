import pandas as pd


# ==============================
# 1. LOAD THE DATA
# ==============================

df = pd.read_csv("students.csv")


# ==============================
# 2. DISPLAY THE DATA
# ==============================

print("\n========== STUDENT DATA ==========")
print(df)


# ==============================
# 3. BASIC INFORMATION
# ==============================

print("\n========== DATA INFORMATION ==========")
print("Number of students:", len(df))
print("Number of columns:", len(df.columns))

print("\nColumns:")
print(df.columns.tolist())


# ==============================
# 4. CALCULATE AVERAGES
# ==============================

df["Average"] = (
    df["Math"] +
    df["Python"] +
    df["English"]
) / 3

print("\n========== STUDENT AVERAGES ==========")
print(df[["Name", "Average"]])


# ==============================
# 5. SUBJECT AVERAGES
# ==============================

print("\n========== SUBJECT AVERAGES ==========")

print("Math:", round(df["Math"].mean(), 2))
print("Python:", round(df["Python"].mean(), 2))
print("English:", round(df["English"].mean(), 2))


# ==============================
# 6. HIGHEST AND LOWEST MARKS
# ==============================

print("\n========== HIGHEST MARKS ==========")

print("Highest Math:", df["Math"].max())
print("Highest Python:", df["Python"].max())
print("Highest English:", df["English"].max())

print("\n========== LOWEST MARKS ==========")

print("Lowest Math:", df["Math"].min())
print("Lowest Python:", df["Python"].min())
print("Lowest English:", df["English"].min())


# ==============================
# 7. FIND TOP STUDENT
# ==============================

top_student = df.loc[df["Average"].idxmax()]

print("\n========== TOP STUDENT ==========")

print("Name:", top_student["Name"])
print("Average:", round(top_student["Average"], 2))


# ==============================
# 8. STUDENTS WITH AVERAGE >= 80
# ==============================

print("\n========== STUDENTS WITH AVERAGE 80+ ==========")

high_scorers = df[df["Average"] >= 80]

print(high_scorers[["Name", "Average"]])


# ==============================
# 9. SORT STUDENTS
# ==============================

print("\n========== STUDENTS RANKED ==========")

ranked_students = df.sort_values(
    "Average",
    ascending=False
)

print(ranked_students[["Name", "Average"]])


# ==============================
# 10. SUMMARY
# ==============================

print("\n========== SUMMARY ==========")

print("Total students:", len(df))
print("Overall average:", round(df["Average"].mean(), 2))
print("Highest average:", round(df["Average"].max(), 2))
print("Lowest average:", round(df["Average"].min(), 2))