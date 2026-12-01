
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Task 1: Load the cleaned student performance dataset
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

df = pd.read_csv(
    os.path.join(project_folder, "cleaned_student_performance.csv")
)

# Create folder for dashboard charts
charts_folder = os.path.join(project_folder, "Charts")
os.makedirs(charts_folder, exist_ok=True)

sns.set_theme(style="whitegrid")


# Task 2: Calculate Total Number of Students
print("\nSTUDENT PERFORMANCE DASHBOARD")

total_students = len(df)

print("\n1. TOTAL NUMBER OF STUDENTS")
print("Total Students:", total_students)


# Task 3: Calculate Average Score for Each Subject
subjects = ["Math", "Science", "English"]

subject_averages = df[subjects].mean().round(2)

print("\n2. AVERAGE SCORE OF EACH SUBJECT")
print(subject_averages.to_string())


# Task 4: Identify Top 5 Performing Students
top_students = df.sort_values(
    by="Average_Score",
    ascending=False
).head(5)

print("\n3. TOP 5 PERFORMING STUDENTS")

print(
    top_students[
        ["Student_Name", "Average_Score", "Performance"]
    ].to_string(index=False)
)


# Task 5: Identify Students Who Need Improvement
improvement_students = df[
    df["Performance"] == "Needs Improvement"
]

print("\n4. STUDENTS WHO NEED IMPROVEMENT")

if not improvement_students.empty:
    print(
        improvement_students[
            ["Student_Name", "Average_Score"]
        ].to_string(index=False)
    )
else:
    print("No students need improvement.")


# Task 6: Identify Subject with Highest Class Average
highest_subject = subject_averages.idxmax()
highest_average = subject_averages.max()

print("\n5. SUBJECT WITH HIGHEST CLASS AVERAGE")
print("Subject:", highest_subject)
print("Class Average:", highest_average)


# Task 7: Visualize Average Marks of Each Subject
plt.figure(figsize=(8, 6))

sns.barplot(
    x=subject_averages.index,
    y=subject_averages.values
)

plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.tight_layout()

plt.savefig(
    os.path.join(charts_folder, "dashboard_subject_averages.png")
)

plt.close()


# Task 8: Visualize Top 5 Performing Students
plt.figure(figsize=(9, 6))

sns.barplot(
    data=top_students,
    x="Student_Name",
    y="Average_Score"
)

plt.title("Top 5 Performing Students")
plt.xlabel("Student Name")
plt.ylabel("Average Score")
plt.tight_layout()

plt.savefig(
    os.path.join(charts_folder, "dashboard_top_5.png")
)

plt.close()


# Task 9: Visualize Students by Performance Category
plt.figure(figsize=(8, 6))

performance_counts = df["Performance"].value_counts()

plt.pie(
    performance_counts,
    labels=performance_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Student Performance Distribution")
plt.tight_layout()

plt.savefig(
    os.path.join(charts_folder, "dashboard_performance.png")
)

plt.close()


# Task 10: Display Final Dashboard Summary
print("\n6. DASHBOARD SUMMARY")

print("Total Students:", total_students)
print("Highest Average Subject:", highest_subject)
print("Highest Subject Average:", highest_average)
print("Top Performer:", top_students.iloc[0]["Student_Name"])
print("Students Needing Improvement:", len(improvement_students))

print("\nDashboard Analysis Completed Successfully!")
print("\nDashboard Charts Saved in:", charts_folder)
