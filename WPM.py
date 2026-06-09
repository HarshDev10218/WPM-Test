import random
import time
from pathlib import Path
def main():
    BASE_DIR = Path(__file__).resolve().parent
    SENTENCES_FILE = BASE_DIR / "sentences.txt"

    with open(SENTENCES_FILE, "r", encoding="utf-8") as file:
        sentences = [line.strip() for line in file if line.strip()]

    sentence = random.choice(sentences)

    print("Type the following sentence:")
    print(sentence)

    input("\nPress Enter when ready...")

    start = time.perf_counter()

    typed = input("\nType here: ")

    end = time.perf_counter()

    elapsed = end - start
    elapsed = max(elapsed, 1.0)

    correct_chars = 0

    for i in range(min(len(sentence), len(typed))):
        if sentence[i] == typed[i]:
            correct_chars += 1

    accuracy = (correct_chars / len(sentence)) * 100

    words = len(typed.split())
    wpm = (words / elapsed) * 60

    print(f"\nTime: {elapsed:.2f} seconds")
    print(f"Accuracy: {accuracy:.2f}%")
    print(f"WPM: {wpm:.2f}")

    if accuracy >= 95:
        print("Excellent accuracy!")
    elif accuracy >= 80:
        print("Good job!")
    else:
        print("Try to focus on accuracy before speed.")

    print("Do you want to play again? (yes/no)")
    choice = input().lower()
    if choice == 'yes':
        main()
    else:
        print("Thank you for playing! Goodbye!")

if __name__ == "__main__":
    main()
