
import json
import os

# JSON file path
FILE_PATH = os.path.join(os.path.dirname(__file__), "students.json")


# 1. Load existing student records automatically when program starts
def load_students():
    try:
        with open(FILE_PATH, "r") as file:
            students = json.load(file)

            if isinstance(students, list):
                return students

            print("Invalid student data format. Starting with empty records.")
            return []

    except FileNotFoundError:
        print("No existing records found. Starting a new student database.")
        return []

    except json.JSONDecodeError:
        print("JSON file is corrupted. Starting with empty records.")
        return []


# 2. Save student records permanently to JSON file
def save_students():
    try:
        with open(FILE_PATH, "w") as file:
            json.dump(students, file, indent=4)

        print("Records saved successfully!")

    except OSError as e:
        print("Error saving records:", e)


# 3. Add new student records
def add_student():
    try:
        roll_number = input("Enter Roll Number: ").strip()

        if not roll_number:
            print("Roll number cannot be empty!")
            return

        # Check for duplicate roll numbers
        for student in students:
            if student["roll_number"] == roll_number:
                print("Student with this roll number already exists!")
                return

        name = input("Enter Student Name: ").strip()

        if not name:
            print("Name cannot be empty!")
            return

        age = int(input("Enter Student Age: "))

        if age <= 0:
            print("Age must be greater than zero!")
            return

        course = input("Enter Course: ").strip()

        if not course:
            print("Course cannot be empty!")
            return

        student = {
            "roll_number": roll_number,
            "name": name,
            "age": age,
            "course": course
        }

        students.append(student)

        save_students()
        print("Student added successfully!")

    except ValueError:
        print("Invalid input! Age must be a number.")


# 4. View all student records
def view_students():
    if not students:
        print("No student records available!")
        return

    print("\n--- Student Records ---")

    for student in students:
        print("------------------------")
        print("Roll Number:", student["roll_number"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])


# 5. Search student records
def search_student():
    roll_number = input("Enter Roll Number to Search: ").strip()

    for student in students:
        if student["roll_number"] == roll_number:
            print("\nStudent Found!")
            print("Roll Number:", student["roll_number"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            return

    print("Student not found!")


# 6. Update existing student records
def update_student():
    roll_number = input("Enter Roll Number to Update: ").strip()

    for student in students:
        if student["roll_number"] == roll_number:

            print("\nStudent Found!")
            print("1. Update Name")
            print("2. Update Age")
            print("3. Update Course")

            choice = input("Choose field to update: ")

            try:
                if choice == "1":
                    new_name = input("Enter New Name: ").strip()

                    if not new_name:
                        print("Name cannot be empty!")
                        return

                    student["name"] = new_name

                elif choice == "2":
                    new_age = int(input("Enter New Age: "))

                    if new_age <= 0:
                        print("Age must be greater than zero!")
                        return

                    student["age"] = new_age

                elif choice == "3":
                    new_course = input("Enter New Course: ").strip()

                    if not new_course:
                        print("Course cannot be empty!")
                        return

                    student["course"] = new_course

                else:
                    print("Invalid choice!")
                    return

                save_students()
                print("Student information updated successfully!")
                return

            except ValueError:
                print("Invalid input! Please enter a valid age.")

    print("Student not found!")


# 7. Delete student records
def delete_student():
    roll_number = input("Enter Roll Number to Delete: ").strip()

    for student in students:
        if student["roll_number"] == roll_number:

            confirmation = input(
                "Are you sure you want to delete this student? (yes/no): "
            ).lower()

            if confirmation == "yes":
                students.remove(student)
                save_students()
                print("Student deleted successfully!")

            else:
                print("Deletion cancelled!")

            return

    print("Student not found!")


# 8. Display total number of students
def total_students():
    print("Total Students:", len(students))


# 9. Main menu and program execution
def main():

    # Automatically load existing records when program starts
    global students
    students = load_students()

    while True:

        print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Total Students")
        print("7. Exit")

        choice = input("Enter Your Choice (1-7): ")

        try:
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
                print("Exiting Student Record Management System...")
                break

            else:
                print("Invalid choice! Please select between 1 and 7.")

        except (KeyError, TypeError) as e:
            print("Invalid student record:", e)


# Start the program
if __name__ == "__main__":
    main()
