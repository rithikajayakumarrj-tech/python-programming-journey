# Challenge 10: Print an inverted star triangle
for i in range(6, 0, -1):
    for j in range(i - 1):
        print("*", end=" ")
    print()
