from student_manager import add_student, view_students, search_student, delete_student, update_student
print("=" * 40)
print(" STUDENT MANAGEMENT SYSTEM ")
print("=" * 40)

print("\nWelcome!")

while True:
    print("\nMenu")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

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
        print("\nThank you for using the Student Management System!")
        break
    else:
        print("This feature will be added in the next step.")