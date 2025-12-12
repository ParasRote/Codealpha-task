import random
words = ["python", "apple", "computer", "school", "friend"]
word = random.choice(words)
guessed = ["_"] * len(word)
guessed_letters = []
max_attempts = 6
attempts = 0

print("Welcome to Hangman!")
print("Guess the word:")
while attempts < max_attempts and "_" in guessed:
    print("\nCurrent word:", " ".join(guessed))
    print("Attempts left:", max_attempts - attempts)
    print("Guessed letters:", guessed_letters)

    letter = input("Enter a letter: ").lower()

    if letter in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(letter)

    if letter in word:
        print("Correct!")
     
        for i in range(len(word)):
            if word[i] == letter:
                guessed[i] = letter
    else:
        print("Wrong letter!")
        attempts += 1
        
if "_" not in guessed:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over! The correct word was:", word)
