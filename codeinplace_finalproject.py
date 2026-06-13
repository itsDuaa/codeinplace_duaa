import random


def main():

    # Flashcard categories
    french = {
        "hello": "salut",
        "dog": "chien",
        "cat": "chat",
        "house": "maison",
        "water": "eau"
    }

    math = {
        "2 + 2": "4",
        "5 x 3": "15",
        "10 - 6": "4",
        "12 / 3": "4",
        "9 + 8": "17"
    }

    science = {
        "Planet closest to the sun": "mercury",
        "Gas humans breathe": "oxygen",
        "Largest mammal": "blue whale",
        "H2O is called": "water",
        "The sun is a": "star"
    }

    print("Welcome to Study Hero!")
    print()

    print("Choose a category:")
    print("1. French")
    print("2. Math")
    print("3. Science")
    print()

    choice = input("Enter 1, 2, or 3: ")
    print()

    # Pick category
    if choice == "1":
        cards = french
        category_name = "French"

    elif choice == "2":
        cards = math
        category_name = "Math"

    else:
        cards = science
        category_name = "Science"

    print("You selected", category_name + "!")
    print()

    # Shuffle questions
    questions = list(cards.keys())
    random.shuffle(questions)

    score = 0
    lives = 3

    # Quiz loop
    for question in questions:

        print("Lives left:", lives)
        print("Score:", score)
        print()

        answer = input(question + ": ")

        # Make answers lowercase
        answer = answer.lower()

        correct_answer = cards[question].lower()

        if answer == correct_answer:
            print("Correct!")
            score += 1

        else:
            print("Incorrect!")
            print("Correct answer:", correct_answer)
            lives -= 1

        print()

        # Game over if no lives left
        if lives == 0:
            print("Game Over!")
            break

    print("--------------------")
    print("FINAL RESULTS")
    print("--------------------")
    print("Score:", score, "/", len(cards))
    print("Lives remaining:", lives)

    if score == len(cards):
        print("Perfect score! Amazing job!")

    elif score >= len(cards) // 2:
        print("Nice work!")

    else:
        print("Keep practicing and try again!")


if __name__ == '__main__':
    main()