# Datheon Python Internship

Python programming internship tasks for the Datheon Standard Internship (1 Month).

## Tasks

| Task | Folder | Status |
|------|--------|--------|
| 1. Hangman Word Guessing Game (Console) | [`task1_hangman`](task1_hangman/) | Done |

---

## Task 1: Hangman (Console)

A terminal-based Hangman game. Guess the hidden word letter by letter before
you run out of 6 mistakes.

### Features

- Random word picked with `random.choice()` from the google-10000-english list
- ASCII gallows art that updates with every wrong guess (7 stages)
- Masked word display, e.g. `D E _ E _ _ _ I N G`
- Tracks guessed letters; repeating a letter **does not** cost a life
- Input validation (single letters A-Z only)
- Victory and defeat screens, running score, play-again option

### Requirements

- Python 3.7+
- Standard library only (`os`, `random`, `urllib.request`)

### How to run

```bash
cd task1_hangman
python3 hangman.py
```

### Word list

On first run the script tries to download the word list and saves it as
`words.txt` next to the script. If you are offline, it falls back to a small
built-in word list, so the game always works.

### Code structure

| Function | Purpose |
|----------|---------|
| `load_words()` | Loads and filters the word list (4+ letters, alphabetic only) |
| `mask_word()` | Builds the masked string from correctly guessed letters |
| `draw()` | Prints the gallows, word, wrong letters and lives left |
| `get_guess()` | Validates input and blocks duplicate guesses |
| `play_round()` | Runs one full game and shows the win/lose screen |
| `main()` | Game loop with score tracking and replay |

### Sample screen

```
      +---+
      |   |
      O   |
     /|\  |
     /    |
          |
    =========

  Word:   D E _ E _ _ _ I N G
  Wrong:  A B C F H
  Lives:  1 / 6
```

---

## Author

Falak Bano | [LinkedIn](https://linkedin.com/in/your-profile) | [GitHub](https://github.com/<aapka-username>)
