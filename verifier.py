e = open("entry.txt", encoding="utf-8").read().strip()
assert 1 <= len(e) <= 199, len(e)
assert e.startswith("Restart required.")
assert len(e.split()) >= 10
print("PASS", len(e), "chars,", len(e.encode()), "bytes,", len(e.split()), "words")
