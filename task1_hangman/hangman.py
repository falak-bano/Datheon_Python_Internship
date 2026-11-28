#!/usr/bin/env python3
"""Hangman - a terminal word guessing game.

Word source (in order of preference):
  1. words.txt next to this script (the google-10000-english list)
  2. Download of that list (if the network is available; saved as words.txt)
  3. A small built-in fallback list

Only the Python standard library is used.
"""

import os
import random
import urllib.request

MAX_MISTAKES = 6
MIN_WORD_LENGTH = 4
WORDS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "words.txt")
WORDS_URL = (
    "https://raw.githubusercontent.com/first20hours/google-10000-english/"
    "master/google-10000-english-no-swears.txt"
)
FALLBACK_WORDS = [
    "python", "keyboard", "monitor", "variable", "function", "program",
    "network", "compiler", "algorithm", "database", "terminal", "gallows",
    "mountain", "elephant", "chocolate", "umbrella", "adventure", "festival",
    "library", "journey", "painting", "triangle", "universe", "hospital",
]

# One ASCII stage per number of mistakes (0-6).
STAGES = [
    r"""
      +---+
      |   |
          |
          |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
          |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|\  |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|\  |
     /    |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|\  |
     / \  |
          |
    =========""",
]

WIN_BANNER = r"""
  __   _____  _   _  __        _____ _  _
  \ \ / / _ \| | | | \ \      / /_ _| \| |
   \ V / (_) | |_| |  \ \ /\ / / | || .` |
    |_| \___/ \___/    \_/\_/ |___|_|\_|
"""

LOSE_BANNER = r"""
   ___   _   __  __ ___    _____   _____ ___
  / __| /_\ |  \/  | __|  / _ \ \ / / __| _ \
 | (_ |/ _ \| |\/| | _|  | (_) \ V /| _||   /
  \___/_/ \_\_|  |_|___|  \___/ \_/ |___|_|_\
"""


def load_words():
    """Return a list of usable lowercase words."""
    words = []
    if not os.path.exists(WORDS_FILE):
        try:
            with urllib.request.urlopen(WORDS_URL, timeout=5) as resp:
                data = resp.read().decode("utf-8")
            with open(WORDS_FILE, "w", encoding="utf-8") as f:
                f.write(data)
        except Exception:
            pass  # offline or blocked: use fallback below
    if os.path.exists(WORDS_FILE):
        with open(WORDS_FILE, encoding="utf-8") as f:
            words = [
                w.strip().lower() for w in f
                if w.strip().isalpha() and len(w.strip()) >= MIN_WORD_LENGTH
            ]
    return words or FALLBACK_WORDS


def mask_word(word, correct):
    """Return the word with unguessed letters replaced by underscores."""
    return " ".join(ch.upper() if ch in correct else "_" for ch in word)


def draw(word, correct, wrong):
    """Render the full game screen."""
    print(STAGES[len(wrong)])
    print(f"\n  Word:   {mask_word(word, correct)}")
    print(f"  Wrong:  {' '.join(sorted(l.upper() for l in wrong)) or '-'}")
    print(f"  Lives:  {MAX_MISTAKES - len(wrong)} / {MAX_MISTAKES}\n")


def get_guess(guessed):
    """Prompt until the player enters a valid, new single letter."""
    while True:
        raw = input("Guess a letter: ").strip().lower()
        if len(raw) != 1 or not raw.isalpha():
            print("  Please enter a single letter (A-Z).")
        elif raw in guessed:
            print(f"  You already guessed '{raw.upper()}'. No penalty - try another.")
        else:
            return raw


def play_round(word):
    """Play one game. Returns True if the player won."""
    correct, wrong = set(), set()
    letters_needed = set(word)

    print(f"\nI'm thinking of a {len(word)}-letter word. You have "
          f"{MAX_MISTAKES} mistakes allowed.")

    while len(wrong) < MAX_MISTAKES and not letters_needed <= correct:
        draw(word, correct, wrong)
        guess = get_guess(correct | wrong)
        if guess in word:
            correct.add(guess)
            print(f"  Nice! '{guess.upper()}' is in the word.")
        else:
            wrong.add(guess)
            print(f"  Sorry, no '{guess.upper()}'.")

    won = letters_needed <= correct
    print(STAGES[len(wrong)])
    if won:
        print(WIN_BANNER)
        print(f"  You guessed it: {word.upper()}")
        print(f"  Mistakes made: {len(wrong)}")
    else:
        print(LOSE_BANNER)
        print(f"  The word was: {word.upper()}")
    return won


def main():
    print("=" * 44)
    print("            H A N G M A N")
    print("=" * 44)
    words = load_words()
    wins = games = 0

    while True:
        won = play_round(random.choice(words))
        games += 1
        wins += won
        print(f"\n  Score: {wins} won / {games} played")
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("\nThanks for playing. Goodbye!")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nGame aborted. Goodbye!")
