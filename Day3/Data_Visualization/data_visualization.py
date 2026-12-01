
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Task 1: Load the cleaned dataset
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

df = pd.read_csv(
    os.path.join(project_folder, "cleaned_student_performance.csv")
)

# Create folder for saving charts inside Day3
charts_folder = os.path.join(project_folder, "Charts")
os.makedirs(charts_folder, exist_ok=True)

# Set visualization style
sns.set_theme(style="whitegrid")


# Task 2: Bar Chart - Average Marks of Each Student
plt.figure(figsize=(10, 6))

sns.barplot(
    data=df,
    x="Student_Name",
    y="Average_Score"
)

plt.title("Average Marks of Each Student")
plt.xlabel("Student Name")
plt.ylabel("Average Score")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(charts_folder, "bar_chart.png"))
plt.close()


# Task 3: Histogram - Distribution of Average Scores
plt.figure(figsize=(8, 6))

sns.histplot(
    data=df,
    x="Average_Score",
    bins=5,
    kde=True
)

plt.title("Distribution of Average Scores")
plt.xlabel("Average Score")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig(os.path.join(charts_folder, "histogram.png"))
plt.close()


# Task 4: Scatter Plot - Comparing Python and Machine Learning Marks
# Math and Science are used because Python and Machine Learning
# columns are not available in the current dataset.

plt.figure(figsize=(8, 6))

sns.scatterplot(
    data=df,
    x="Math",
    y="Science",
    hue="Performance",
    s=100
)

plt.title("Math vs Science Marks")
plt.xlabel("Math Marks")
plt.ylabel("Science Marks")
plt.tight_layout()
plt.savefig(os.path.join(charts_folder, "scatter_plot.png"))
plt.close()


# Task 5: Pie Chart - Distribution of Students by Performance
performance_counts = df["Performance"].value_counts()

plt.figure(figsize=(8, 6))

plt.pie(
    performance_counts,
    labels=performance_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Distribution of Students by Performance")
plt.tight_layout()
plt.savefig(os.path.join(charts_folder, "pie_chart.png"))
plt.close()


# Task 6: Box Plot - Spread of Marks in All Subjects
subjects = ["Math", "Science", "English"]

plt.figure(figsize=(8, 6))

sns.boxplot(data=df[subjects])

plt.title("Spread of Marks Across All Subjects")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.tight_layout()
plt.savefig(os.path.join(charts_folder, "box_plot.png"))
plt.close()


# Task 7: Display Visualization Summary
print("\nDATA VISUALIZATION COMPLETED")
print("\nTotal Charts Generated: 5")

print("\nGenerated Chart Files:")
print("1. bar_chart.png")
print("2. histogram.png")
print("3. scatter_plot.png")
print("4. pie_chart.png")
print("5. box_plot.png")

print("\nAll charts saved successfully in the Charts folder.")
print("\nCharts Location:", charts_folder)
