import random

WORDS = ["python", "vector", "matrix", "tensor", "module"]
MAX_WRONG = 6


def play_hangman() -> None:
    secret_word = random.choice(WORDS)
    guessed_letters: list[str] = []
    wrong_guesses = 0

    print("=== Hangman Game ===")
    print(f"You have {MAX_WRONG} incorrect guesses allowed.\n")

    while wrong_guesses < MAX_WRONG:
        display = " ".join(
            letter if letter in guessed_letters else "_" for letter in secret_word
        )
        print(f"Word: {display}")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")
        print(f"Remaining wrong guesses: {MAX_WRONG - wrong_guesses}")

        if "_" not in display:
            print(f"\nCongratulations! You guessed the word: {secret_word}")
            return

        guess = input("Enter a single letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabetic character.\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Good guess!\n")
        else:
            wrong_guesses += 1
            print("Wrong guess!\n")

    print(f"\nGame over! The word was: {secret_word}")


if __name__ == "__main__":
    play_hangman()