import random

WORDS = [
    "python",
    "computer",
    "program",
    "keyboard",
    "monitor",
    "developer",
]


def play_game():
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = set()
    max_wrong_guesses = 6

    print("Welcome to Hangman!")

    while len(wrong_guesses) < max_wrong_guesses:
        displayed_word = " ".join(
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        )

        print(f"\nWord: {displayed_word}")
        print(f"Wrong guesses left: {max_wrong_guesses - len(wrong_guesses)}")

        if all(letter in guessed_letters for letter in secret_word):
            print("You won! You guessed the word.")
            return

        guess = input("Guess one letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one letter.")
            continue

        if guess in guessed_letters or guess in wrong_guesses:
            print("You already guessed that letter.")
            continue

        if guess in secret_word:
            guessed_letters.add(guess)
            print("Good guess!")
        else:
            wrong_guesses.add(guess)
            print("That letter is not in the word.")

    print(f"\nGame over! The word was: {secret_word}")


def main():
    while True:
        play_game()

        play_again = input("\nPlay again? (y/n): ").strip().lower()
        if play_again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()