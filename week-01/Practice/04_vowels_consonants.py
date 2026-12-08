
def count_vowels_and_consonants(text: str) -> tuple[int, int]:
    """
    Count vowels and consonants in a given string.

    Args:
        text: Input string.

    Returns:
        A tuple containing vowel count and consonant count.
    """
    vowels = "aeiou"
    vowel_count = 0
    consonant_count = 0

    for character in text.lower():
        if character.isalpha() and character.isascii():
            if character in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    return vowel_count, consonant_count


def main() -> None:
    """Get input and display vowel and consonant counts."""
    text = input("Enter a string: ")

    vowels, consonants = count_vowels_and_consonants(text)

    print(f"Total vowels: {vowels}")
    print(f"Total consonants: {consonants}")


if __name__ == "__main__":
    main()
