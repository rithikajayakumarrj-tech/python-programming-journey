# Word and Character Counter
# Counts characters, words, vowels, and consonants in a sentence.

sentence = input("Enter the sentence: ")

print("Total characters:", len(sentence))

words = sentence.split()
print("Total words:", len(words))

vowel = 0
consonant = 0

for character in sentence:
    character = character.lower()

    if character == "a" or character == "e" or character == "i" or character == "o" or character == "u":
        vowel += 1
    elif "a" <= character <= "z":
        consonant += 1

print("Vowels:", vowel)
print("Consonants:", consonant)
