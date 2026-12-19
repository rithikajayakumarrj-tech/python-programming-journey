# Challenge 11: Number Guessing Game
while True:
    guess = int(input("Enter your guess: "))

    if guess == 50:
        print("Congratulations! You guessed the number.")
        break
    else:
        print("Try again.")
