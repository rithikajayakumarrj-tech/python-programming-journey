# Day 1 - Student Grade Calculator (Three Subjects)

name=input("Enter the name:")
maths_marks=int(input("Enter the maths mark:"))
while maths_marks<0 or maths_marks>100:
    print("Invalid mark entered for maths. Please enter a mark between 0 and 100.")
    maths_marks=int(input("Enter the maths mark again: "))
python_marks=int(input("Enter the python mark:"))
while python_marks<0 or python_marks>100:
    print("Invalid mark entered for python. Please enter a mark between 0 and 100.")
    print("Enter the python mark again=")
    python_marks=int(input("Enter the python mark again: "))
sql_marks=int(input("Enter the sql mark:"))
while sql_marks<0 or sql_marks>100:
    print("Invalid mark entered for sql. Please enter a mark between 0 and 100.")
    print("Enter the sql mark again=")
    sql_marks=int(input("Enter the sql mark again: "))
total=maths_marks+python_marks+sql_marks
average=total/3
if maths_marks>=35 and python_marks>=35 and sql_marks>=35:
    result="Pass"
else:
    result="Fail"
if result=="Pass":
    if average>=90:
        grade="A"
    elif average>=80:
        grade="B"
    elif average>=70:
        grade="C"
    elif average>=50:
        grade="D"
    else:
        grade="E"
else:
    grade="F"
print("_________________________________________")
print("STUDENT GRADE CALCULATOR")
print("_________________________________________")
print(f"Name: {name}")
print(f"Total Marks: {total}")
print(f"Average Marks: {average}")
print(f"Result for {name}: {result}")
print(f"Overall Grade for {name}: {grade}")
print("_________________________________________")
