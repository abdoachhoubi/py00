import sys


def is_int_string(value: str) -> bool:
    """Return True if ``value`` represents a signed base-10 integer."""
    try:
        int(value)
        return True
    except ValueError:
        return False


def filter_words(sentence: str, length: int) -> list:
    """Return the words of ``sentence`` whose length is strictly greater
    than ``length``. Uses one list comprehension and one lambda."""
    longer_than = (lambda word: len(word) > length)
    return [word for word in sentence.split() if longer_than(word)]


def main() -> None:
    """Validate CLI arguments and print the filtered list of words."""
    try:
        assert len(sys.argv) == 3, "the arguments are bad"
        sentence, raw_n = sys.argv[1], sys.argv[2]
        assert not is_int_string(sentence), "the arguments are bad"
        assert is_int_string(raw_n), "the arguments are bad"
        print(filter_words(sentence, int(raw_n)))
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
