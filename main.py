# main.py

from student import (
    add_student,
    view_students,
    search_student,
    remove_student
)
from file_handler import load_students, save_students

def show_menu():
    print("\n=========== MENU ===========")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Remove Student")
    print("5. Exit")
    print("============================")


def main():
    print("Welcome to the Student Record Management System!")
    print("Loading student records from students.csv... ", end="")

    students = load_students()
    print("Done!")

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)
            save_students(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            remove_student(students)
            save_students(students)

        elif choice == "5":
            print("Thank you for using the Student Record Management System. Goodbye!")
            break

        else:
            print("Error: Invalid choice. Please select a valid option.")


if __name__ == "__main__":
    main()
