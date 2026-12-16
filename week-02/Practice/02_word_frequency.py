
"""
Program 2: Word Frequency Counter
Description: Counts the frequency of each word using a dictionary.
"""

import re


def count_word_frequency(text: str) -> dict:
    """Return the frequency of each word."""

    words = re.findall(r"\b[\w']+\b", text.lower())
    frequency = {}

    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    return frequency


def main() -> None:
    sentence = input("Enter a sentence: ").strip()

    if not sentence:
        print("Please enter some text.")
        return

    frequency = count_word_frequency(sentence)

    print("\n========== WORD FREQUENCY ==========")

    for word, count in sorted(frequency.items()):
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()
