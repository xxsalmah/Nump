import pandas as pd
import matplotlib.pyplot as plt


data = {
    "Hours_Studied": [1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 7, 8],
    "Exam_Score": [42, 48, 51, 58, 62, 67, 71, 76, 79, 84, 89, 95]
}

df = pd.DataFrame(data)


print("========== DATA ==========")
print(df)


# Calculate correlation
correlation = df["Hours_Studied"].corr(df["Exam_Score"])

print("\n========== CORRELATION ==========")
print("Correlation:", round(correlation, 2))


# Create scatter plot
plt.figure()

plt.scatter(
    df["Hours_Studied"],
    df["Exam_Score"]
)

plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.title("Hours Studied vs Exam Score")

plt.show()