"""Fixes for words Kokoro says wrong. Write squares as plain "f7", "a5"; never "eff seven" or "ay five"."""
import re
def say(s):
    assert not re.search(r"\b(eff|ay|gee|dee|cee|bee|aitch) (one|two|three|four|five|six|seven|eight)\b", s), "write squares as f7, not letters spelled out: " + s
    return re.sub(r"\bElo\b", "Eelo", s)
# Names the voice gets wrong, fixed by sound: (what the phonemizer writes, what it should be)
SOUNDS = [("dʒˌɪjuːˈəʊkəʊ piˈanəʊ", "dʒwˈəʊkəʊ pjˈɑːnəʊ")]   # Giuoco Piano
def speak(k, s, voice, speed):
    p = k.tokenizer.phonemize(say(s), "en-gb")
    for a, b in SOUNDS: p = p.replace(a, b)
    assert "Giuoco" not in s or "dʒwˈəʊkəʊ" in p, p
    return k.create(p, voice=voice, speed=speed, is_phonemes=True)
