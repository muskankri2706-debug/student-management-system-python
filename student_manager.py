from file_handler import save_student
import csv
students = []
def add_student():
    print("\n===== Add Student =====")

    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    branch = input("Enter Branch: ")
    semester = input("Enter Semester: ")
    cgpa = input("Enter CGPA: ")

    student = {
        "roll": roll,
        "name": name,
        "branch": branch,
        "semester": semester,
        "cgpa": cgpa
    }

    students.append(student)
    save_student(student)

    print("\nStudent added successfully!")


def view_students():
    print("\n===== Student List =====")

    try:
        with open("students.csv", "r", newline="") as file:
            reader = csv.DictReader(file)

            for student in reader:
                print(f"Roll Number : {student['roll']}")
                print(f"Name        : {student['name']}")
                print(f"Branch      : {student['branch']}")
                print(f"Semester    : {student['semester']}")
                print(f"CGPA        : {student['cgpa']}")
                print("-" * 35)

    except FileNotFoundError:
        print("No student records found.")

def search_student():
    print("\n===== Search Student =====")

    roll = input("Enter Roll Number to search: ")

    found = False

    with open("students.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for student in reader:
            if student["roll"] == roll:
                print("\nStudent Found!")
                print(f"Roll Number : {student['roll']}")
                print(f"Name        : {student['name']}")
                print(f"Branch      : {student['branch']}")
                print(f"Semester    : {student['semester']}")
                print(f"CGPA        : {student['cgpa']}")

                found = True
                break

    if found == False:
        print("Student not found.")  

def delete_student():
    print("\n===== Delete Student =====")

    roll = input("Enter Roll Number to delete: ")

    students_list = []
    found = False

    with open("students.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for student in reader:
            if student["roll"] != roll:
                students_list.append(student)
            else:
                found = True

    if found:
        with open("students.csv", "w", newline="") as file:
            fieldnames = ["roll", "name", "branch", "semester", "cgpa"]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(students_list)

        print("Student deleted successfully!")

    else:
        print("Student not found.")

def update_student():
    print("\n===== Update Student =====")

    roll = input("Enter Roll Number to update: ")

    students_list = []
    found = False

    with open("students.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for student in reader:
            if student["roll"] == roll:
                print("Student Found!")

                student["name"] = input("Enter New Name: ")
                student["branch"] = input("Enter New Branch: ")
                student["semester"] = input("Enter New Semester: ")
                student["cgpa"] = input("Enter New CGPA: ")

                found = True

            students_list.append(student)

    if found:
        with open("students.csv", "w", newline="") as file:
            fieldnames = ["roll", "name", "branch", "semester", "cgpa"]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(students_list)

        print("Student updated successfully!")

    else:
        print("Student not found.")                      