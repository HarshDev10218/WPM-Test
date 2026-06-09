import random
import time
from pathlib import Path

def main():
    """Main function that runs the typing speed test."""
    BASE_DIR = Path(__file__).resolve().parent
    SENTENCES_FILE = BASE_DIR / "sentences.txt"

    # Load sentences from file with error handling
    try:
        with open(SENTENCES_FILE, "r", encoding="utf-8") as file:
            sentences = [line.strip() for line in file if line.strip()]
        
        if not sentences:
            print("Error: No sentences found in sentences.txt!")
            return
    except FileNotFoundError:
        print(f"Error: File not found: {SENTENCES_FILE}")
        print("Please make sure 'sentences.txt' is in the same directory as WPM.py")
        return

    # Game loop - allows user to play multiple times without recursion
    while True:
        sentence = random.choice(sentences)

        print("\n" + "="*60)
        print("Type the following sentence:")
        print("="*60)
        print(sentence)

        input("\nPress Enter when ready...")

        start = time.perf_counter()

        typed = input("\nType here: ")

        end = time.perf_counter()

        # Calculate elapsed time (don't enforce minimum)
        elapsed = end - start
        
        # Avoid division by zero
        if elapsed < 0.01:
            elapsed = 0.01
            print("\n⚠️  Warning: Typing was too fast. Setting minimum to 0.01 seconds.")

        # Calculate accuracy properly
        # Count correct characters up to the length of the shorter string
        correct_chars = 0
        min_len = min(len(sentence), len(typed))
        
        for i in range(min_len):
            if sentence[i] == typed[i]:
                correct_chars += 1

        # Accuracy should account for both missing and extra characters
        max_len = max(len(sentence), len(typed))
        accuracy = (correct_chars / max_len) * 100 if max_len > 0 else 0

        # Calculate WPM based on words typed
        words = len(typed.split())
        wpm = (words / elapsed) * 60

        # Display results
        print("\n" + "="*60)
        print("RESULTS")
        print("="*60)
        print(f"Time: {elapsed:.2f} seconds")
        print(f"Accuracy: {accuracy:.2f}%")
        print(f"WPM: {wpm:.2f}")
        print("="*60)

        # Performance feedback based on accuracy
        if accuracy >= 95:
            print("🏆 Excellent accuracy!")
        elif accuracy >= 80:
            print("👍 Good job!")
        else:
            print("💪 Focus on accuracy before speed.")

        # Ask user if they want to play again with validation
        print()
        while True:
            choice = input("Do you want to play again? (yes/no): ").strip().lower()
            if choice in ['yes', 'y']:
                break
            elif choice in ['no', 'n']:
                print("\nThank you for playing! Goodbye!")
                return
            else:
                print("Invalid input. Please enter 'yes' or 'no'.")

if __name__ == "__main__":
    main()
