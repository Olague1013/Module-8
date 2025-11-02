import json

# Function to print all student data
def print_students(student_list):
    for student in student_list:
        print(f"{student['L_Name']}, {student['F_Name']} : ID = {student['Student_ID']} , Email = {student['Email']}")
    print()

# Load JSON data
with open('students.json', 'r') as file:
    students = json.load(file)

print("Original Student List:")
print_students(students)

# Add your own student record
new_student = {
    "F_Name": "Andrew",
    "L_Name": "Olague",
    "Student_ID": 99999,
    "Email": "aolague@gmail.com"
}

# Append new student
students.append(new_student)

print("Updated Student List (with new entry):")
print_students(students)

# Write updated data back to JSON file
with open('students.json', 'w') as file:
    json.dump(students, file, indent=4)

print("✅ The students.json file has been updated successfully.")
