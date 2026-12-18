# Mini Project: Student Mark Calculator

name = input("Enter the name: ")
semester = int(input("Enter the semester: "))

maths = int(input("Enter the maths mark: "))
if maths >= 35:
    print("Pass")
else:
    print("Fail")

python = int(input("Enter the python mark: "))
if python >= 35:
    print("Pass")
else:
    print("Fail")

sql = int(input("Enter the SQL mark: "))
if sql >= 35:
    print("Pass")
else:
    print("Fail")

total = maths + python + sql
average = total / 3

if maths >= 35 and python >= 35 and sql >= 35:
    result = "Pass"
else:
    result = "Fail"

if result == "Pass":
    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "E"
else:
    grade = "F"

print("_________________________________________")
print("              STUDENT MARKS              ")
print("_________________________________________")
print(f"Name: {name}")
print(f"Semester: {semester}")
print(f"Total: {total}")
print(f"Average mark: {average:.2f}")
print(f"Average above 70: {average > 70}")
print(f"Grade: {grade}")
print(f"Result: {result}")
print("_________________________________________")
