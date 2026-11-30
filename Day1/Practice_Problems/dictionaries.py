#Problem1:Create a student record dictionary
student = {
    "name": "Ali",
    "roll_number": 101,
    "age": 20,
    "course": "Computer Science"
}
print("1. Student Record:", student)
# Problem 2: Calculate average marks of students
students = {
    "Ali": [80, 85, 90],
    "Sara": [75, 80, 85],
    "Ahmed": [90, 95, 85]
}
for name, marks in students.items():
    average = sum(marks) / len(marks)
    print(name, "Average Marks:", average)
#Problem3:Count the frequency of words in a sentence
sentence = "Python is easy and Python is powerful"
word_frequency = {}
for word in sentence.split():
    word_frequency[word] = word_frequency.get(word, 0) + 1
print("3. Word Frequency:", word_frequency)
