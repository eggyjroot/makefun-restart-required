import pathlib
t = pathlib.Path("entry.txt").read_text(encoding="utf-8").strip()
checks = {
    "1..199 chars": 1 <= len(t) <= 199,
    "not whitespace only": bool(t.strip()),
    "single line": "\n" not in t,
    "on-subject restart": "restart" in t.lower(),
    "malice confession": "we waited" in t.lower(),
    "witness share-screen": "share your screen" in t.lower(),
    "tabs+unsaved": "tabs" in t.lower() and "unsaved" in t.lower(),
    "trivial payoff": "2px" in t,
    "verbatim 30%": "30% there" in t,
    "undoing changes": "Undoing changes" in t,
    "contrast punch": "His stayed. Yours didn't." in t,
    "fake buttons": "[Later*]" in t,
}
for k, v in checks.items():
    print(("PASS" if v else "FAIL"), k)
print("chars:", len(t), "bytes:", len(t.encode()))
assert all(checks.values())
