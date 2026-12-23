import csv
import json


# Function to calculate total marks
def calculate_total(marks):
    return sum(marks)


# Function to calculate grade
def calculate_grade(total):
    if total >= 240:
        return "A"
    elif total >= 210:
        return "B"
    elif total >= 180:
        return "C"
    else:
        return "D"


# Create an empty list
students = []


# Read student records from CSV
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:

        marks = [
            int(row["python"]),
            int(row["java"]),
            int(row["dbms"])
        ]

        total = calculate_total(marks)
        grade = calculate_grade(total)

        students.append({
            "id": row["id"],
            "name": row["name"],
            "marks": marks,
            "total": total,
            "grade": grade
        })


# Read supplementary JSON data
with open("sample.json", "r") as file:
    extra_data = json.load(file)


# Combine student and supplementary data
for student in students:
    student["city"] = extra_data[student["id"]]["city"]


# Save combined results into JSON
with open("combined_result.json", "w") as file:
    json.dump(students, file, indent=4)


# Display final output
print("Student records processed successfully!")
print(json.dumps(students, indent=4))