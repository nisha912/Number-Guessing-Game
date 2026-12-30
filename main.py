import random
import string
from collections import Counter


# Number Guessing Game
def number_guessing_game():

    best_score = 0

    while True:

        secret_number = random.randint(1, 100)
        attempts = 0
        max_attempts = 10
        score = 100

        print("\n===== NUMBER GUESSING GAME =====")
        print("Guess a number between 1 and 100")
        print("You have 10 attempts.")

        while attempts < max_attempts:

            try:
                guess = int(input("Enter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue

            except ValueError:
                print("Please enter a valid number.")
                continue

            attempts += 1

            if guess == secret_number:
                print("Correct! You won!")
                break

            elif guess < secret_number:
                print("Too Low!")

            else:
                print("Too High!")

            score = max(0, 100 - (attempts * 10))

        if guess == secret_number:
            print("Attempts:", attempts)
            print("Your Score:", score)

            if score > best_score:
                best_score = score

        else:
            print("Game Over!")
            print("Secret Number:", secret_number)
            print("Your Score: 0")

        print("Best Score:", best_score)

        replay = input("Play again? (yes/no): ").lower()

        if replay != "yes":
            break


# Word Counter
def count_words():

    filename = input("Enter text file name: ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("File not found:", filename)
        return

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = text.split()

    word_counts = Counter(words)

    print("\n===== WORD COUNTER =====")

    print("Total Words:", sum(word_counts.values()))
    print("Unique Words:", len(word_counts))

    print("\nTop 10 Most Common Words:")

    for word, count in word_counts.most_common(10):
        print(f"{word:<15}{count:>5}")


# Main Menu
while True:

    print("\n===== MAIN MENU =====")
    print("1. Play Number Guessing Game")
    print("2. Count Words in a File")
    print("3. Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        number_guessing_game()

    elif choice == "2":
        count_words()

    elif choice == "3":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please try again.")