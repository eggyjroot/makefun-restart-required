"""Restart Required to Update: The Honest One-Line Popup (R2 remedial).

R1 diagnosis: the exam/proctor entry placed #22/3,590 (689.102). The visible
R1 neighbors #17-#27 all stack the field-family code the R1 entry skipped:
malice confession ("we waited/watched/picked"), brief-literal stakes (tabs
count + named unsaved file + boss/screen-share witness), trivial update
payoff (icon moved 2-3 pixels, one new emoji), fake popup buttons. A fresh
census (160 sampled artifacts, field 3,590) measured the empty cells this
entry adds on top of that stack: verbatim update-screen text (5.0% of field)
and "Undoing changes" (0/160) -- the real Windows rollback screen ("You're
30% there. Please keep your computer on." / "Something didn't go as planned.
No need to worry--undoing changes."). The punch contrasts the boss's work
surviving with the user's being undone, then the decorative Later button.
"""
import os

ENTRY = "Restart required. We waited for your boss's 'share your screen': 47 tabs, Deck_FINAL unsaved, to move an icon 2px. 'You're 30% there.' 'Undoing changes.' His stayed. Yours didn't. [Now] [Later*]"


def entry_line() -> str:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be one line"
    return ENTRY


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry_line())
