import sys

args = sys.argv[1:]
try:
    assert len(args) <= 1, "more than one argument is provided"
    if len(args) == 1:
        try:
            number = int(args[0])
        except ValueError:
            raise AssertionError("argument is not an integer")
        if number % 2 == 0:
            print("I'm Even.")
        else:
            print("I'm Odd.")
except AssertionError as e:
    print(f"AssertionError: {e}")
