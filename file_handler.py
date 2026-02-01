# file_handler.py

import csv
import os

FILENAME = "students.csv"


def load_students():
    students = []

    if not os.path.exists(FILENAME):
        return students

    with open(FILENAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append({
                "name": row["name"],
                "roll": int(row["roll"]),
                "email": row["email"],
                "department": row["department"]
            })

    return students


def save_students(students):
    with open(FILENAME, "w", newline="") as file:
        fieldnames = ["name", "roll", "email", "department"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for student in students:
            writer.writerow(student)
