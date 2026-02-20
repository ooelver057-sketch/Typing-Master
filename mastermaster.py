import random

WORDS = [
    "six", "seven", "sea", "Eat", "Cheescake",
    "Hate", "Beige", "grape", "raisin", "Chip",
    "Greek", "chicken", "Test", "Fish", "Fart",
    "Campfire", "Ice", "wall", "aura", "looksmaxing"
]

TOTAL_WORDS = 15


def main():
    random.shuffle(WORDS)
    words = WORDS[:TOTAL_WORDS]

    mistakes = 0
    correct = 0

    print("Typing Game Started!\n")

    for i, word in enumerate(words, start=1):
        print(f"Word {i}/{TOTAL_WORDS}: {word}")
        user_input = input("Type the word: ")

        if user_input == word:
            print("Correct!\n")
            correct += 1
        else:
            print("Incorrect!\n")
            mistakes += 1

    accuracy = (correct / TOTAL_WORDS) * 100

    print("Game finished!")
    print(f"Mistakes: {mistakes}")
    print(f"Accuracy: {accuracy:.2f}%")

if __name__ == "__main__":
    main()