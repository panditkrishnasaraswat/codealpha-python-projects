import random

# Predefined list of 5 words
words = ["apple", "banana", "cherry", "grape", "orange"]

# Choose a random word
word_to_guess = random.choice(words)
guessed_letters = []  # Store guessed letters
wrong_guesses = 0
max_wrong_guesses = 6

print("Welcome to Hangman!")
print("You have 6 incorrect guesses allowed.\n")

# Create a hidden version of the word (underscores)
display_word = ["_"] * len(word_to_guess)

# Main game loop
while wrong_guesses < max_wrong_guesses and "_" in display_word:
    print("Word: ", " ".join(display_word))
    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.\n")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in word_to_guess:
        print("Good guess!\n")
        for i in range(len(word_to_guess)):
            if word_to_guess[i] == guess:
                display_word[i] = guess
    else:
        wrong_guesses += 1
        print(f"Wrong guess! You have {max_wrong_guesses - wrong_guesses} tries left.\n")

# Game over conditions
if "_" not in display_word:
    print("Congratulations! You guessed the word:", word_to_guess)
else:
    print("Game Over! The word was:", word_to_guess)
