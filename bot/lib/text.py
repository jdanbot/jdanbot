def prettyword(
    n: int,
    forms: list[str] | tuple[str, str, str] | str,
) -> str:
    if isinstance(forms, str):
        return forms

    if n % 100 in [11, 12, 13, 14]:
        return forms[2]

    elif n % 10 == 1:
        return forms[0]

    elif n % 10 in [2, 3, 4]:
        return forms[1]

    else:
        return forms[2]


def fix_words(text: str) -> str:
    namelist = [
        ["у́", "у"],
        ["на Украин", "в Украин"],
    ]

    for name in namelist:
        text = text.replace(*name)

    return text
