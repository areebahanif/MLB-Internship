
import json

with open("/content/drive/MyDrive/Day2/JSON_Practice_Programs/students.json", "r") as file:
    student = json.load(file)

print(student)
