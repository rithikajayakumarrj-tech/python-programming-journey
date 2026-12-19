# Smart Number Analyser System
# Features: Prime check, odd/even check, multiplication table,
# sum of natural numbers, and repeated number analysis.

while True:
    # Get number from user
    i = int(input("Enter the number: "))

    # Check prime or not
    if i <= 1:
        print("The given number is not a prime number")
    else:
        is_prime = True
        for j in range(2, i):
            if i % j == 0:
                is_prime = False
                break

        if is_prime:
            print("The given number is a prime number")
        else:
            print("The given number is not a prime number")

    # Check odd or even
    if i % 2 == 0:
        print("The given number is even number")
    else:
        print("The given number is odd number")

    # Print multiplication table
    for n in range(1, 11):
        a = i * n
        print(f"{i}*{n}={a}")

    # Calculate sum of natural numbers
    if i >= 1:
        total = 0
        for n in range(1, i + 1):
            total += n
        print("The sum of natural numbers is", total)
    else:
        print("It cannot be calculated")

    # Ask whether to continue
    while True:
        d = input("Do you want to analyse another number (yes/no): ").strip().lower()

        if d == "no" or d == "yes":
            break
        else:
            print("Invalid input entered! Try again")

    if d == "no":
        print("Thank you!")
        break
