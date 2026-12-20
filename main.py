
import random
import string
from collections import Counter


# Number Guessing Game
def number_guessing_game():
    best_score = 0

    while True:
        secret_number = random.randint(1, 100)
        attempts = 0
        max_attempts = 7
        score = 100

        print("\n===== NUMBER GUESSING GAME =====")
        print("Guess a number between 1 and 100.")
        print("You have 7 attempts.")

        while attempts < max_attempts:
            try:
                guess = int(input("\nEnter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue

            except ValueError:
                print("Invalid input! Enter a whole number.")
                continue

            attempts += 1

            if guess == secret_number:
                print("\nCongratulations! You guessed correctly!")
                score = max(0, 100 - (attempts - 1) * 10)
                print("Attempts:", attempts)
                print("Your score:", score)

                if score > best_score:
                    best_score = score
                    print("New best score!")

                break

            elif guess < secret_number:
                print("Too low! Try a higher number.")

            else:
                print("Too high! Try a lower number.")

        else:
            print("\nGame over!")
            print("The correct number was:", secret_number)
            print("Your score: 0")

        print("Best score:", best_score)

        play_again = input("\nPlay again? (yes/no): ").lower()

        if play_again not in ("yes", "y"):
            break


# Word Counter
def count_words(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("\nFile not found:", path)
        print("Please check the file name and location.")
        return

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = text.split()
    counts = Counter(words)

    print("\n===== WORD COUNTER =====")
    print("Total words:", len(words))
    print("Unique words:", len(counts))

    if not words:
        print("The file is empty. No words to count.")
        return

    print("\nTop 10 Most Common Words")
    print("-" * 25)
    print(f"{'Word':<15}{'Count':>10}")
    print("-" * 25)

    for word, count in counts.most_common(10):
        print(f"{word:<15}{count:>10}")


# Main Menu
def main():
    while True:
        print("\n================================")
        print(" NUMBER GUESSING & WORD COUNTER")
        print("================================")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a File")
        print("3. Quit")

        choice = input("\nEnter your choice (1-3): ")

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            filename = input(
                "Enter text file name (default: sample.txt): "
            ).strip()

            if not filename:
                filename = "sample.txt"

            count_words(filename)

        elif choice == "3":
            print("\nThank you for using this program!")
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")


if __name__ == "__main__":
    main()
