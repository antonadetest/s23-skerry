"""Tide table reader."""


def table(text):
    rows = text.splitlines()
    return [eval(r) for r in rows]
