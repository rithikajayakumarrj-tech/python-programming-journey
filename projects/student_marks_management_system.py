# Student Marks Management System
# Day 4 practical project - Python Lists

students = [
    ["Arun", 85],
    ["Vasan", 90],
    ["Rithvik", 75],
    ["Priya", 95],
    ["Kavi", 65]
]

names = [student[0] for student in students]
marks = [student[1] for student in students]

print("Student names:", names)
print("Student marks:", marks)

# Calculate total and average
total = 0
for student_mark in marks:
    total += student_mark

average = total / len(marks)
print("Total:", total)
print("Average:", average)

# Find highest and lowest marks
highest = marks[0]
lowest = marks[0]

for student_mark in marks:
    if student_mark > highest:
        highest = student_mark
    if student_mark < lowest:
        lowest = student_mark

print("Highest mark:", highest)
print("Lowest mark:", lowest)

# Display students scoring above 80
print("Students scoring above 80:")
for student_name, student_mark in students:
    if student_mark > 80:
        print(student_name, student_mark)

# Search for a student by name
search = input("Enter the name: ")

if search in names:
    print("Student found")
else:
    print("Student not found")
