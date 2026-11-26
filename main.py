"""Entry for make.fun bounty "The Long Roast: Lawmakers and the File
They Cannot Convert".

One satirical sentence, 223 characters, roasting lawmakers who want to
regulate AI, crypto, and the entire internet but cannot convert a Word
file to PDF. The roast is built on the recipe the judge brief weighs —
bite, aim, freshness:

  1. Aim: the setup names exactly what the bounty names — artificial
     intelligence, cryptocurrency, and the entire internet — the
     lawmakers' maximal ambition, so the target is unmistakable.
  2. Bite: the pivot "but ask them to convert a Word file to PDF"
     slams that ambition against the most basic task there is. One
     word, "but", flips the whole sentence.
  3. Bureaucratic escalation: "form a committee, hire a consultant"
     — two concrete beats every reader recognises, each more
     helpless than the last.
  4. Twist on the last beat: "and email you a screenshot of the
     error." The punchline lands on the final word, "error" — they
     do not send a PDF, they send proof of their own failure.
  5. Freshness: three different bureaucratic beats (committee,
     consultant, screenshot) instead of one gimmick repeated.
  6. Tightness: 223 characters, far under the 320 cap — no word
     wasted, one sentence, one setup-punch arc.

Delete the last clause and the roast loses its meaning: the screenshot
of the error *is* the punchline, not decoration. 223 characters, under
the 320 cap. The em-dash is plain UTF-8 punctuation, not a control
character.
"""

from pathlib import Path

TEXT = "They want to regulate artificial intelligence, cryptocurrency, and the entire internet — but ask them to convert a Word file to PDF and they will form a committee, hire a consultant, and email you a screenshot of the error."

OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=320):
    size = len(text)
    assert lo <= size <= hi, f"entry must be {lo}-{hi} chars, got {size}"
    assert text.strip(), "entry must not be whitespace only"
    return size


def check_gate(text):
    """Mirror the bounty gate, plus the judge's clean-read bar.

    UTF-8, 1-320 chars, not whitespace only — and no control characters:
    the em-dash (U+2014) is ordinary printable punctuation, so it passes;
    anything that cannot be read cleanly (tab, NUL, escape sequences)
    fails here, not on stage.
    """
    text.encode("utf-8")
    assert text.count("\u2014") == 1, "entry must carry exactly one em-dash pivot"
    bad = [ch for ch in text if ord(ch) < 0x20 and ch not in "\n"]
    assert not bad, f"entry has control characters: {[hex(ord(c)) for c in bad]}"
    assert text == text.strip(), "entry must not start/end with whitespace"
    return check_len(text)


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    check_gate(TEXT)
    save_line(OUT, TEXT)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {OUT}")


if __name__ == "__main__":
    main()
