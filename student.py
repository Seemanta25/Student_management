# student.py

def is_valid_name(name):
    return name.strip() != "" and name.replace(" ", "").isalpha()


def is_valid_email(email):
    return "@" in email and "." in email and email.strip() != ""


def add_student(students):
    name = input("Enter Student Name: ").strip()
    if not is_valid_name(name):
        print("Error: Student name must be a valid string.")
        return

    roll = input("Enter Roll Number: ").strip()
    if not roll.isdigit():
        print("Error: Roll number must be an integer.")
        return
    roll = int(roll)

    for student in students:
        if student["roll"] == roll:
            print("Error: Roll number already exists for another student.")
            return

    email = input("Enter Email: ").strip()
    if not is_valid_email(email):
        print("Error: Invalid email address.")
        return

    department = input("Enter Department: ").strip()
    if department == "":
        print("Error: Department cannot be empty.")
        return

    students.append({
        "name": name,
        "roll": roll,
        "email": email,
        "department": department
    })

    print("Student record added successfully!")


def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n===== All Students =====")
    for i, student in enumerate(students, start=1):
        print(f"{i}. Name : {student['name']}")
        print(f"   Roll : {student['roll']}")
        print(f"   Email : {student['email']}")
        print(f"   Department : {student['department']}\n")
    print("========================")


def search_student(students):
    term = input("Enter search term (name/email/roll): ").lower().strip()
    found = False

    for student in students:
        if (term in student["name"].lower() or
            term in student["email"].lower() or
            term == str(student["roll"])):

            if not found:
                print("\nSearch Result:\n")
            found = True
            print(f"Name : {student['name']}")
            print(f"Roll : {student['roll']}")
            print(f"Email : {student['email']}")
            print(f"Department : {student['department']}\n")

    if not found:
        print("No matching student found.")


def remove_student(students):
    roll = input("Enter the roll number of the student to delete: ").strip()
    if not roll.isdigit():
        print("Error: Roll number must be an integer.")
        return

    roll = int(roll)

    for student in students:
        if student["roll"] == roll:
            confirm = input(
                f"Are you sure you want to delete student with roll number {roll}? (y/n): "
            ).lower()

            if confirm == "y":
                students.remove(student)
                print("Student record deleted successfully!")
            else:
                print("Deletion cancelled.")
            return

    print("Error: Student with this roll number not found.")
