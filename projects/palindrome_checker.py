# Palindrome Checker
# Checks whether a word reads the same forwards and backwards.

while True:
    word = input("Enter the word: ").strip().lower()
    print(word[::-1])

    if word == word[::-1]:
        print("The given word is a palindrome")
    else:
        print("The given word is not a palindrome")

    while True:
        ask = input("Do you want to test another word (yes/no)? ").strip().lower()

        if ask == "yes" or ask == "no":
            break
        else:
            print("Invalid input entered!")

    if ask == "no":
        print("Thank you!")
        break
