"""Restart Required to Update: The Honest One-Line Popup (final RB).

R2 diagnosis: the P3 entry fell to #1,725/5,360. A fresh census (160 sampled
artifacts) measured the saturated cells P3 stacked (tabs 75%, unsaved 73.8%,
fake buttons 35%) and the empty cells it should have kept alone: verbatim
update-screen text ("You're 30% there.", 0/160), "Undoing changes" (0/160),
and payroll/payday (payday 0/160). External one-liner code verified
2026-12-12: the funny word goes last, nothing after the reveal; specific
beats general; cut words between setup and punch. RB therefore drops the
saturated tabs/buttons, keeps malice confession ("We waited"), boss witness,
trivial payoff (icon 2px), and both verbatim empty cells, and ends on the
punch word itself: "payday."

Final RB, approved by jroot 2026-12-12; raw output 160 of 199.
"""
import os

ENTRY = "Restart required. We waited for Payroll_FINAL, boss watching, 47 salaries unsaved, to move an icon 2px. 'You're 30% there.' 'Undoing changes.' Including payday."


def entry_line() -> str:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be one line"
    return ENTRY


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry_line())
