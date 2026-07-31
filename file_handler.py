import csv

def save_student(student):
    with open("students.csv", "a", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["roll", "name", "branch", "semester", "cgpa"]
        )

        if file.tell() == 0:
            writer.writeheader()

        writer.writerow(student)