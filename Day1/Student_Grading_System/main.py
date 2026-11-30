#Creating a Student Grading system
#Takes student name and class as input.
student_name = input("Enter student name: ")
student_class = input("Enter student class: ")
#Takes subjects and marks as input.
subjects = {}
number_of_subjects = int(input("Enter number of subjects: "))
for i in range(number_of_subjects):
    subject = input(f"Enter subject {i + 1} name: ")
    marks = float(input(f"Enter marks for {subject} (out of 100): "))
    subjects[subject] = marks
#Calculates the average marks.
total_marks = sum(subjects.values())
average = total_marks / number_of_subjects
#Assigns grades based on the average.
if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 40:
    grade = "C"
else:
    grade = "F"
# Display Student Result
print("\n ____________STUDENT RESULT____________")
print("Student Name:", student_name)
print("Class:", student_class)

print("\nSubject Marks:")
for subject, marks in subjects.items():
    print(subject, ":", marks)

print("Total Marks:", total_marks)
print("Average Marks:", round(average, 2))
print("Final Grade:", grade)
print("<------------------------------------------->")
