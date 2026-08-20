import pandas as pd
import matplotlib.pyplot as plt


# Load the dataset
df = pd.read_csv("students.csv")


# Calculate average
df["Average"] = (
    df["Math"] +
    df["Python"] +
    df["English"]
) / 3


# ==============================
# 1. BAR CHART - STUDENT AVERAGES
# ==============================

plt.figure()

plt.bar(df["Name"], df["Average"])

plt.xlabel("Student")
plt.ylabel("Average Mark")
plt.title("Student Average Marks")

plt.show()


# ==============================
# 2. BAR CHART - SUBJECT AVERAGES
# ==============================

subject_averages = [
    df["Math"].mean(),
    df["Python"].mean(),
    df["English"].mean()
]

subjects = ["Math", "Python", "English"]

plt.figure()

plt.bar(subjects, subject_averages)

plt.xlabel("Subject")
plt.ylabel("Average Mark")
plt.title("Average Mark by Subject")

plt.show()


# ==============================
# 3. LINE GRAPH
# ==============================

plt.figure()

plt.plot(df["Name"], df["Average"], marker="o")

plt.xlabel("Student")
plt.ylabel("Average Mark")
plt.title("Student Average Trend")

plt.show()


# ==============================
# 4. SCATTER PLOT
# ==============================

plt.figure()

plt.scatter(df["Math"], df["Python"])

plt.xlabel("Math Mark")
plt.ylabel("Python Mark")
plt.title("Math vs Python Marks")

plt.show()