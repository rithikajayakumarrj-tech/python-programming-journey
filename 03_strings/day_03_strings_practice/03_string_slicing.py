# Day 3 - String Slicing
# Practice: start, stop, and step

word = input("Enter the word: ")

print("First three characters:", word[:3])
print("Last three characters:", word[-3:])
print("Reversed word:", word[::-1])
print("Every second character:", word[::2])
print("Without first and last characters:", word[1:-1])
