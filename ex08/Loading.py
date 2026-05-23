import os


def ft_tqdm(lst: range) -> None:
    """Yield each element of ``lst`` while drawing a tqdm-style progress
    bar on the current line. The bar adapts to the terminal width."""
    total = len(lst)
    try:
        columns = os.get_terminal_size().columns
    except OSError:
        columns = 80
    for index, element in enumerate(lst):
        current = index + 1
        percent = int(current / total * 100)
        prefix = f"{percent:3d}%|["
        suffix = f"]| {current}/{total}"
        bar_width = max(1, columns - len(prefix) - len(suffix))
        filled = int(current / total * bar_width)
        if filled == 0:
            bar = " " * bar_width
        elif filled >= bar_width:
            bar = "=" * (bar_width - 1) + ">"
        else:
            bar = "=" * (filled - 1) + ">" + " " * (bar_width - filled)
        print(f"\r{prefix}{bar}{suffix}", end="", flush=True)
        yield element
