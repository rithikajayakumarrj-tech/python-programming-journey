# Challenge 12: Number Guessing Game with hints
while True:
    guess = int(input("Enter your guess: "))

    if guess == 50:
        print("Congratulations! You guessed the number.")
        break
    elif guess < 50:
        print("Your guess is too low.")
    else:
        print("Your guess is too high.")
