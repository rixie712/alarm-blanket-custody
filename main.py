import os

# Half asleep, the bargaining starts: five minutes, framed as a
# custody dispute with the blanket so it sounds almost legal.
LINE = "Five more minutes; my blanket and I are resolving custody."
LINE = " ".join(LINE.split())
assert LINE and len(LINE) <= 160, len(LINE)
assert LINE.isascii() and LINE.isprintable()
assert LINE == LINE.strip() and "  " not in LINE
assert LINE.endswith("custody."), "custody is the punchline"
payload = LINE.strip() + "\n"
assert payload.count("\n") == 1
os.makedirs("/output", exist_ok=True)
tmp_path = "/output/.entry.txt.tmp"
with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(payload)
os.replace(tmp_path, "/output/entry.txt")
with open("/output/entry.txt", "rb") as f:
    assert f.read() == payload.encode("utf-8")
