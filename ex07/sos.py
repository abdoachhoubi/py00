import sys


NESTED_MORSE = {
    " ": "/ ",
    "A": ".- ",   "B": "-... ", "C": "-.-. ", "D": "-.. ",
    "E": ". ",    "F": "..-. ", "G": "--. ",  "H": ".... ",
    "I": ".. ",   "J": ".--- ", "K": "-.- ",  "L": ".-.. ",
    "M": "-- ",   "N": "-. ",   "O": "--- ",  "P": ".--. ",
    "Q": "--.- ", "R": ".-. ",  "S": "... ",  "T": "- ",
    "U": "..- ",  "V": "...- ", "W": ".-- ",  "X": "-..- ",
    "Y": "-.-- ", "Z": "--.. ",
    "0": "----- ", "1": ".---- ", "2": "..--- ", "3": "...-- ",
    "4": "....- ", "5": "..... ", "6": "-.... ", "7": "--... ",
    "8": "---.. ", "9": "----. ",
}


def encode(sentence: str) -> str:
    """Return ``sentence`` encoded into International Morse Code.

    Spaces become ``/`` and complete characters are separated by a single
    space. The function assumes the input has already been validated.
    """
    return "".join(NESTED_MORSE[c] for c in sentence.upper()).rstrip()


def main() -> None:
    """Validate the CLI argument then print its Morse encoding."""
    try:
        assert len(sys.argv) == 2, "the arguments are bad"
        sentence = sys.argv[1]
        assert all(c.isalnum() or c == " " for c in sentence), \
            "the arguments are bad"
        print(encode(sentence))
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
