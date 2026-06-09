# ⌨️ Typing Speed Test (WPM Calculator)

A simple command-line typing speed test written in Python. The program randomly selects a sentence from a text file, measures how long it takes you to type it, calculates your typing speed (Words Per Minute), and reports your accuracy.

---

## Features

* Random sentence selection
* Measures typing time precisely
* Calculates Words Per Minute (WPM)
* Computes typing accuracy
* Performance feedback based on accuracy
* Play again option
* Uses external text file for sentence storage
* No third-party libraries required

---

## Project Structure

```text
.
├── WPM.py           # Main typing speed test program
├── sentences.txt    # Collection of typing sentences
└── README.md        # Project documentation
```

---

## Requirements

* Python 3.x

No additional packages are required.

---

## Running the Program

Execute:

```bash
python WPM.py
```

---

## How It Works

1. Loads sentences from `sentences.txt`.
2. Randomly selects one sentence.
3. Displays the sentence to the user.
4. Starts a timer when the user begins typing.
5. Records the typed input.
6. Calculates:

* **Elapsed Time**
* **Accuracy Percentage**
* **Words Per Minute (WPM)**

7. Provides feedback based on accuracy:

| Accuracy      | Feedback                       |
| ------------- | ------------------------------ |
| 95% or higher | Excellent accuracy!            |
| 80% - 94%     | Good job!                      |
| Below 80%     | Focus on accuracy before speed |

8. Allows the user to play again.

---

## Example

```text
Type the following sentence:

Learning how to type without looking at the keyboard takes regular practice.

Press Enter when ready...

Type here: Learning how to type without looking at the keyboard takes regular practice.

Time: 18.52 seconds
Accuracy: 100.00%
WPM: 38.88

Excellent accuracy!

Do you want to play again? (yes/no)
```

---

## Files

### `WPM.py`

Main program that:

* Loads sentences
* Measures typing speed
* Calculates accuracy
* Displays performance statistics
* Handles replay functionality

### `sentences.txt`

Contains multiple sentences used for typing practice. Categories include:

* General English
* Workplace and Productivity
* Numbers and Punctuation

New sentences can be added by inserting one sentence per line.

---

## Formula Used

### Words Per Minute (WPM)

```text
WPM = (Number of Words Typed ÷ Time in Seconds) × 60
```

### Accuracy

```text
Accuracy = (Correct Characters ÷ Total Characters in Original Sentence) × 100
```

---

## Future Improvements

* Difficulty levels (Easy, Medium, Hard)
* Colored terminal output
* Typing history and statistics
* High-score leaderboard
* Character-by-character error highlighting
* Timer modes (30 sec, 60 sec, 120 sec)
* Support for paragraphs instead of single sentences
* GUI version using Tkinter or PyQt
* Multiplayer typing races

---

## Example Output

```text
Time: 23.45 seconds
Accuracy: 92.15%
WPM: 45.32

Good job!
```

---

## Author

Built with **Python** using only standard libraries:

* `random`
* `time`
* `pathlib`

---

## License

This project is open-source and available under the MIT License.
