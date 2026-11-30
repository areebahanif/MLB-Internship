
import json

student = {
    "name": "Areeba",
    "age": 22,
    "course": "Artificial Intelligence",
    "marks": 85
}

with open("/content/drive/MyDrive/Day2/JSON_Practice_Programs/students.json", "w") as file:
    json.dump(student, file, indent=4)
