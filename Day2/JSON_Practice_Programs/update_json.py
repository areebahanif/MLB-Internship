
import json

with open("/content/drive/MyDrive/Day2/JSON_Practice_Programs/students.json", "r") as file:
    student = json.load(file)

student["marks"] = 95
student["age"] = 23

with open("/content/drive/MyDrive/Day2/JSON_Practice_Programs/students.json", "w") as file:
    json.dump(student, file, indent=4)
    print("Student information updated successfully!")
