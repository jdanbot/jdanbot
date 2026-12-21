def unite(*args, separator: str = " ", end: str = "") -> str:
    return separator.join([*map(str, args)]) + end
