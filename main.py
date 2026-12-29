"""Monday Ate My Alarm: Your Funniest One-Line Excuse.

Prints one funny excuse line (max 160 chars) and also writes it to
/output/entry.txt, which is where the grader reads it.

Selection notes
---------------
Brief: exactly one funny excuse line, 160 characters or fewer, for a
Monday morning disaster - the alarm, the keys and your patience all
missing. Judged pairwise on which line is funnier.

Winning-line audit: an event, not a premise (I fed Monday the alarm);
first-person confession (the note is in my own handwriting, so the
reader completes the inference that I wrote my own excuse); two exact
anchors (6:00, the 9:30 stand-up); a quoted second voice (the note);
the hinge is "fed" - Monday was fed, and the handwriting reframes who
really did the feeding and the writing.

Revision: a second pass added the brief's third missing item (my
patience) alongside the alarm and the keys; a longer draft hit 163
and was cut back under the cap - format re-audited after revision.

Format audit on the final text: 159 characters, printable ASCII, one
line, no title, no list.
"""

import os

LINE = (
    "I fed Monday my 6:00 alarm hoping it would choke; it swallowed my "
    "keys and my patience, then left a note in my own handwriting: "
    "'See you at the 9:30 stand-up.'"
)


def verify(text):
    assert len(text) <= 160, len(text)
    assert len(text) == 159, len(text)
    assert "\n" not in text and "\r" not in text
    assert text == text.strip() and "  " not in text
    assert all(32 <= ord(c) <= 126 for c in text)
    for anchor in ("6:00", "9:30", "handwriting", "fed Monday", "patience"):
        assert anchor in text, anchor


def main():
    verify(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
