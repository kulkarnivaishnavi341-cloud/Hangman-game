import random

def hangman_game():
    """
    A simple text-based Hangman game.
    """
    # 1. Predefined list of words
    word_list = ["python", "program", "console", "integer", "string"]

    # Choose a word randomly from the list
    secret_word = random.choice(word_list)
    word_length = len(secret_word)

    # Initialize variables
    display = ["_"] * word_length
    guessed_letters = set()
    incorrect_guesses = 0
    max_incorrect_guesses = 6
    game_over = False

    print("🐍 Welcome to Hangman!")
    print(f"The word has {word_length} letters.")
    print(f"You have {max_incorrect_guesses} incorrect guesses allowed.")
    print(f"Current word: {' '.join(display)}")
    print("-" * 30)

    # Main game loop
    while not game_over:
        try:
            # Get player's guess
            guess = input("Guess a letter: ").lower()

            # Input validation
            if not guess.isalpha() or len(guess) != 1:
                print("🚫 Invalid input. Please enter a single letter.")
                continue

            # Check if the letter has already been guessed
            if guess in guessed_letters:
                print(f"You already guessed the letter '{guess}'. Try again.")
                continue

            # Add the new guess to the set of guessed letters
            guessed_letters.add(guess)

            # Check if the guess is in the secret word
            if guess in secret_word:
                print("✅ Correct guess!")
                # Update the display
                for i in range(word_length):
                    if secret_word[i] == guess:
                        display[i] = guess
            else:
                # Incorrect guess
                incorrect_guesses += 1
                print(f"❌ Incorrect guess! You have {max_incorrect_guesses - incorrect_guesses} guesses left.")

            # Display the current state
            print(f"\nGuessed letters: {', '.join(sorted(list(guessed_letters)))}")
            print(f"Current word: {' '.join(display)}")
            print("-" * 30)

            # Check for win condition
            if "_" not in display:
                game_over = True
                print(f"🎉 **Congratulations! You guessed the word: '{secret_word}'**")

            # Check for lose condition
            if incorrect_guesses >= max_incorrect_guesses:
                game_over = True
                print("💀 **Game Over!** You ran out of guesses.")
                print(f"The secret word was: '{secret_word}'")

        except EOFError:
            print("\nGame interrupted. Exiting.")
            break
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")
            break

# Run the game
if __name__ == "__main__":
    hangman_game()
