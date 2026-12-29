"""Fixes for words Kokoro says wrong. Write squares as plain "f7", "a5"; never "eff seven" or "ay five"."""
import re
def say(s):
    assert not re.search(r"\b(eff|ay|gee|dee|cee|bee|aitch) (one|two|three|four|five|six|seven|eight)\b", s), "write squares as f7, not letters spelled out: " + s
    return re.sub(r"\bElo\b", "Eelo", s)
