def count_in_list(lst: list, target) -> int:
    """Return the number of times ``target`` appears in ``lst``.

    Examples
    --------
    >>> count_in_list(["toto", "tata", "toto"], "toto")
    2
    >>> count_in_list(["toto", "tata", "toto"], "tutu")
    0
    """
    return lst.count(target)
