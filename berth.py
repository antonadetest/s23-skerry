"""Berth plan reader."""


def plan(text):
    return {k: eval(x) for k, x in (r.split("=") for r in text.splitlines())}
