import random


# Categories and words
categories = {
    "food": ["pizza", "burger", "biryani", "banana", "apple"],
    "animal": ["tiger", "rabbit", "elephant", "monkey", "zebra"],
    "humanname": ["ahmed", "fatima", "ali", "ayesha", "hamza"]
}

print("=" * 40)
print("          HANGMAN GAME")
print("=" * 40)
print("Choose a category:")
print("1. Food")
print("2. Animal")
print("3. Human Name")

choice = input("\nEnter your choice (1-3): ")

# Select category
if choice == "1":
    category = "food"
elif choice == "2":
    category = "animal"
elif choice == "3":
    category = "humanname"
else:
    print("Invalid choice! Default category is Food.")
    category = "food"

# Random word
secret_word = random.choice(categories[category])

# Hidden word
display = ["_"] * len(secret_word)

guesses = 6
guessed_letters = []

print("\nCategory:", category.title())
print("Let's Start!\n")

# Game Loop
while guesses > 0:

    print("-" * 40)
    print("Word: ", " ".join(display))
    print("Guesses Left:", guesses)
    print("Used Letters:", " ".join(guessed_letters))

    guess = input("\nEnter a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    # Already guessed
    if guess in guessed_letters:
        print("You already entered this letter.")
        continue

    guessed_letters.append(guess)

    # Correct Guess
    if guess in secret_word:
        print("Correct Guess!")

        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess

    # Wrong Guess
    else:
        guesses -= 1
        print("Wrong Guess!")

    # Win Condition
    if "_" not in display:
        print("\nCongratulations!")
        print("You guessed the word:", secret_word.upper())
        print("You Win!")
        break

# Lose Condition
if guesses == 0:
    print("\nGame Over!")
    print("The correct word was:", secret_word.upper())

print("\nThanks for playing!")