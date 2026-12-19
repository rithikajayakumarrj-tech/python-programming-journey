# Challenge 13: Prime Number Checker
while True:
    number = int(input("Enter the number: "))

    if number <= 1:
        print("The given number is not a prime number.")
    else:
        is_prime = True

        for divisor in range(2, number):
            if number % divisor == 0:
                is_prime = False
                break

        if is_prime:
            print("The given number is a prime number.")
        else:
            print("The given number is not a prime number.")
