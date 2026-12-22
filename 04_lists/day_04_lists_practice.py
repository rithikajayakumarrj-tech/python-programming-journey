# Day 4 - Python Lists Practice
# Topics: creation, indexing, slicing, updating, methods, loops,
# membership, count/index, copying, nested lists, comprehensions, enumerate.

# 1. Creating and accessing a list
numbers = [12, 45, 7, 89, 23, 56]
print("First item:", numbers[0])
print("Last item:", numbers[-1])

# 2. Slicing
print("First three:", numbers[:3])
print("From index 2:", numbers[2:])

# 3. Updating a list
numbers[0] = 100
print("Updated:", numbers)

# 4. Adding items
fruits = ["Apple", "Banana"]
fruits.append("Orange")
fruits.insert(1, "Mango")
fruits.extend(["Grapes", "Pineapple"])
print("After adding:", fruits)

# 5. Removing items
fruits.remove("Mango")
removed = fruits.pop()
print("After removing:", fruits)
print("Popped item:", removed)

# 6. Sorting and reversing
values = [5, 2, 9, 1, 7]
values.sort()
print("Sorted:", values)
values.reverse()
print("Reversed:", values)

# 7. Sum and average using a loop
total = 0
for value in numbers:
    total += value
average = total / len(numbers)
print("Total:", total)
print("Average:", average)

# 8. Largest and smallest using loops
largest = numbers[0]
smallest = numbers[0]
for value in numbers:
    if value > largest:
        largest = value
    if value < smallest:
        smallest = value
print("Largest:", largest)
print("Smallest:", smallest)

# 9. Membership operators
languages = ["Python", "Java", "C++"]
print("Python" in languages)
print("Ruby" not in languages)

# 10. count() and index()
fruit_names = ["Apple", "Banana", "Apple", "Orange", "Banana", "Apple"]
print("Apple count:", fruit_names.count("Apple"))
print("Banana first index:", fruit_names.index("Banana"))

# 11. Copying a list
original = ["Arun", "Vasan", "Rithvik"]
backup = original.copy()
backup.append("Priya")
print("Original:", original)
print("Backup:", backup)

# 12. Nested lists
students = [["Arun", 85], ["Vasan", 90], ["Rithvik", 95]]
print("Second student's mark:", students[1][1])
students[0][1] = 95
print("Updated students:", students)

# 13. List comprehension
even_numbers = [value for value in numbers if value % 2 == 0]
squares = [value ** 2 for value in numbers]
print("Even numbers:", even_numbers)
print("Squares:", squares)

# 14. enumerate()
for index, fruit in enumerate(fruit_names, start=1):
    print(index, fruit)
