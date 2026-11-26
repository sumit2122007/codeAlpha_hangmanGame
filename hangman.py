import random

# List of 5 predefined words 
words = ["PYTHON", "COMPUTER", "DJANGO", "PROGRAM", "CODING"]

# Select a random word
word = random.choice(words)

# Number of incorrect guesses
incorrect_guesses = 0

# Maximum incorrect guesses
max_guesses = 6

# Store guessed letters
guessed_letters = []

print("================================")
print("       WELCOME TO HANGMAN GAME ")
print("================================")


while incorrect_guesses < max_guesses:

    print("\nWord:", end=" ")

    for letter in word:
        if letter in guessed_letters:
            print(letter, end=" ")
        else:
            print("_", end=" ")

    guess = input("\n\nGuess a letter: ").upper()


    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct Guess!")
    else:
        incorrect_guesses += 1
        print("Wrong Guess!")
        print("Incorrect Attempts:", incorrect_guesses)


    if all(letter in guessed_letters for letter in word):
        print("\nWord:", " ".join(word))
        print("\nCongratulations! You Win!")
        break

if incorrect_guesses == max_guesses:
    print("\nGame Over!")
    print("The correct word was:", word)