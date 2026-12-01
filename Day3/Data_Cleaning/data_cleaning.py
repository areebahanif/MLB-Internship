
import pandas as pd

# Task 1: Load the student performance dataset
df = pd.read_csv("../students.csv")

print("STUDENT PERFORMANCE DATA CLEANING")
print("\nOriginal Dataset:")
print(df.to_string(index=False))


# Task 2: Check for missing values
print("\n1. MISSING VALUES CHECK")

missing_values = df.isnull().sum()

print(missing_values)
print("Total Missing Values:", missing_values.sum())


# Task 3: Remove duplicate records
print("\n2. DUPLICATE RECORDS CHECK")

duplicates = df.duplicated().sum()
print("Duplicate Records Found:", duplicates)

df = df.drop_duplicates()

print("Duplicate Records Removed:", duplicates)
print("Remaining Records:", len(df))


# Task 4: Rename one or more columns
print("\n3. RENAME COLUMNS")

df.rename(columns={
    "Name": "Student_Name"
}, inplace=True)

print("Updated Column Names:", df.columns.tolist())


# Task 5: Create Average_Score column
print("\n4. CALCULATE AVERAGE SCORE")

subjects = ["Math", "Science", "English"]

df["Average_Score"] = df[subjects].mean(axis=1).round(2)

print(df[["Student_Name", "Average_Score"]].to_string(index=False))


# Task 6: Create Performance column based on Average_Score
print("\n5. ASSIGN PERFORMANCE CATEGORIES")

def assign_performance(score):

    if score >= 90:
        return "Excellent"
    elif score >= 80:
        return "Good"
    elif score >= 70:
        return "Average"
    else:
        return "Needs Improvement"


df["Performance"] = df["Average_Score"].apply(assign_performance)

print(
    df[["Student_Name", "Average_Score", "Performance"]]
    .to_string(index=False)
)



# Task 7: Save the cleaned dataset inside the Day3 folder
print("\n6. SAVE CLEANED DATASET")

import os

# Get the main Day3 project folder
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Define output file path
output_path = os.path.join(
    project_folder,
    "cleaned_student_performance.csv"
)

# Save cleaned dataset
df.to_csv(output_path, index=False)

print("File saved successfully!")
print("Saved Location:", output_path)


# Display the final cleaned dataset
print("\nFINAL CLEANED DATASET")
print(df.to_string(index=False))

print("\nTotal Students:", len(df))
print("Total Columns:", len(df.columns))
print("Data Cleaning Completed Successfully!")


