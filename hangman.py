import random

# Word categories
easy_words = ["cat", "dog", "sun", "pen", "book"]
medium_words = ["python", "react", "django", "laptop", "school"]
hard_words = ["developer", "javascript", "framework", "algorithm", "database"]

# Hangman stages (ASCII)
stages = [
"""
  -----
  |   |
      |
      |
      |
      |
=========
""",
"""
  -----
  |   |
  O   |
      |
      |
      |
=========
""",
"""
  -----
  |   |
  O   |
  |   |
      |
      |
=========
""",
"""
  -----
  |   |
  O   |
 /|   |
      |
      |
=========
""",
"""
  -----
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
"""
  -----
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
"""
  -----
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
"""
]

def choose_word():
    print("\nChoose Difficulty:")
    print("1. Easy\n2. Medium\n3. Hard")
    
    choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        return random.choice(easy_words)
    elif choice == "2":
        return random.choice(medium_words)
    else:
        return random.choice(hard_words)

def play_game():
    word = choose_word()
    guessed_letters = []
    wrong_guesses = 0
    max_attempts = len(stages) - 1

    print("\n🎮 Hangman Game Started!")

    while wrong_guesses < max_attempts:
        print(stages[wrong_guesses])

        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word)

        if "_" not in display_word:
            print("🎉 You Won!")
            return 1

        guess = input("Enter a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("⚠️ Enter a valid letter")
            continue

        if guess in guessed_letters:
            print("⚠️ Already guessed!")
            continue

        guessed_letters.append(guess)

        if guess not in word:
            wrong_guesses += 1
            print("❌ Wrong!")
        else:
            print("✅ Correct!")

    print(stages[wrong_guesses])
    print(f"💀 You Lost! Word was: {word}")
    return 0


# Main game loop
score = 0

while True:
    score += play_game()

    print(f"\n🏆 Score: {score}")

    again = input("Play again? (y/n): ").lower()
    if again != "y":
        print("👋 Thanks for playing!")
        break