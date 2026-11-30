
import json

file_path = "/content/drive/MyDrive/Day2/JSON_Practice_Programs/students.json"

with open(file_path, "r") as file:
    students = json.load(file)

# Convert existing dictionary into a list if needed
if isinstance(students, dict):
    students = [students]

new_student = {
    "name": "Ali",
    "age": 21,
    "course": "Artificial Intelligence",
    "marks": 90
}

students.append(new_student)

with open(file_path, "w") as file:
    json.dump(students, file, indent=4)

print("New student added successfully!")
print("New Student Information:")
print(new_student)
