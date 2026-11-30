
import pandas as pd

# 1. Load the dataset
file_path = "/content/drive/MyDrive/Day2/Student_Performance_Analysis_Project/students.csv"

df = pd.read_csv(file_path)

print("Student Performance Dataset:")
print(df)

# 2. Display basic dataset information
print("\nDataset Information:")
df.info()

subjects = ["Math", "Science", "English"]

# 3. Calculate average marks for each subject
print("\nAverage Marks for Each Subject:")
print(df[subjects].mean())

# Calculate individual student averages
df["Average"] = df[subjects].mean(axis=1)

# 4. Identify top 5 performing students
print("\nTop 5 Performing Students:")
top_students = df.sort_values(by="Average", ascending=False).head(5)
print(top_students)

# 5. Find students scoring below average
overall_average = df["Average"].mean()

print("\nOverall Class Average:", overall_average)

print("\nStudents Scoring Below Average:")
below_average = df[df["Average"] < overall_average]
print(below_average)

# 6. Display total number of students
print("\nTotal Number of Students:", len(df))

# 7. Save analyzed dataset as a new CSV file
output_path = "/content/drive/MyDrive/Day2/Student_Performance_Analysis_Project/analyzed_students.csv"

df.to_csv(output_path, index=False)

print("\nAnalyzed dataset saved successfully!")
