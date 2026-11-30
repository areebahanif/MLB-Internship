
students = []
#Add Student
#3 input checks added too (Bonus Challange)
def add_student():
    name = input("Enter student name: ").strip()
    roll_number = input("Enter roll number: ").strip()
    age = input("Enter age: ").strip()
    course = input("Enter course: ").strip()
    if not name or not roll_number or not age or not course:
        print("Error: All fields are required.")
        return
    if not age.isdigit() or int(age) <= 0:
        print("Error: Enter a valid age.")
        return
    if any(student["roll_number"] == roll_number for student in students):
        print("Error: Roll number already exists.")
        return
    student = {
        "name": name,
        "roll_number": roll_number,
        "age": int(age),
        "course": course
    }
    students.append(student)
    print("Student added successfully!")
#View All Students
def view_students():
    if not students:
        print("No student records found.")
        return
    for student in students:
        print("\n", student)
#Search Student( Bonus Challange)
def search_student():
    roll_number = input("Enter roll number to search: ").strip()
    for student in students:
        if student["roll_number"] == roll_number:
            print("Student Found:", student)
            return
    print("Student not found.")
#Update Student Information
def update_student():
    roll_number = input("Enter roll number to update: ").strip()
    for student in students:
        if student["roll_number"] == roll_number:
            name = input("Enter new name: ").strip()
            age = input("Enter new age: ").strip()
            course = input("Enter new course: ").strip()
            if not name or not age or not course or not age.isdigit() or int(age) <= 0:
                print("Error: Enter valid information.")
                return
            student["name"] = name
            student["age"] = int(age)
            student["course"] = course
            print("Student updated successfully!")
            return
    print("Student not found.")
#Delete Student
def delete_student():
    roll_number = input("Enter roll number to delete: ").strip()
    for student in students:
        if student["roll_number"] == roll_number:
            students.remove(student)
            print("Student deleted successfully!")
            return
    print("Student not found.")
# Display Total Number of Students(Bonus challange)
def total_students():
    print("Total Number of Students:", len(students))
# Menu-Driven Interface(Bonus challange)
while True:
    print("\n___________STUDENT RECORD MANAGEMENT___________")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student Information")
    print("5. Delete Student")
    print("6. Display Total Students")
    print("7. Exit")
    choice = input("Enter your choice (1-7): ").strip()
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        total_students()
    elif choice == "7":
        print("Exiting Student Record Management System.")
        break
    else:
        print("Invalid choice. Please select 1-7.")
