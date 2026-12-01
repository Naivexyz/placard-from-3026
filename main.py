# Placard from 3026 — make.fun entry.
# One original sentence, written in this session. The program writes it to
# <output>/entry.txt (MAKEFUN_OUTPUT_DIR overrides /output for local
# checks) and prints exactly that sentence to stdout.
# Deterministic: no input, no network, no randomness, no clock.

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The object is the household microwave: a box that heated food with
# invisible waves in thirty-second bursts, and the ritual was reheating
# the same mug of coffee all day while never once waiting for the beep.
LINE = (
    "Kitchen reheating box, circa 2026, which heated food with invisible "
    "waves in thirty-second bursts, a cycle its owners repeated on the same "
    "mug of coffee three times before noon, always opening the door before the beep."
)

os.makedirs(OUT_DIR, exist_ok=True)
assert 1 <= len(LINE) <= 280 and "\n" not in LINE, "entry must be one line of 1-280 chars"
assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be exactly one sentence"
with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
