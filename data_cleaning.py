
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load Dataset
df = pd.read_csv("students_data.csv")

print("ORIGINAL DATASET")
print(df)

print("\nDataset Information:")
print(df.info())

# 2. Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Remove Duplicate Records
df = df.drop_duplicates()

print("\nDuplicates Removed Successfully!")

# 4. Handle Missing Values
df["Marks"] = df["Marks"].fillna(df["Marks"].median())
df["Attendance"] = df["Attendance"].fillna(
    df["Attendance"].median()
)

print("\nMissing Values Handled Successfully!")

# 5. Detect and Remove Outliers using IQR
Q1 = df["Marks"].quantile(0.25)
Q3 = df["Marks"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

df = df[
    (df["Marks"] >= lower_limit) &
    (df["Marks"] <= upper_limit)
]

print("\nOutliers Removed Successfully!")

# 6. Save Cleaned Dataset
df.to_csv("cleaned_data.csv", index=False)

print("\nCleaned Dataset:")
print(df)

# 7. Create Visualizations
sns.set_theme(style="whitegrid")

# Department-wise Student Count
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Department")
plt.title("Department-wise Student Count")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("department_count.png")
plt.show()

# Marks Distribution
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="Marks", bins=8, kde=True)
plt.title("Student Marks Distribution")
plt.tight_layout()
plt.savefig("marks_distribution.png")
plt.show()

# Attendance vs Marks
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="Attendance",
    y="Marks",
    hue="Department"
)
plt.title("Attendance vs Marks")
plt.tight_layout()
plt.savefig("attendance_vs_marks.png")
plt.show()

# 8. Final Summary
print("\nPROJECT COMPLETED SUCCESSFULLY!")
print("Total Cleaned Students:", len(df))
print("Average Marks:", round(df["Marks"].mean(), 2))
print("Average Attendance:", round(df["Attendance"].mean(), 2))
print("Cleaned dataset and charts saved successfully!")
