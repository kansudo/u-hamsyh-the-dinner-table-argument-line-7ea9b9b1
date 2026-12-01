"""The Dinner Table Argument Line: one sharp, funny sentence arguing an
unpopular food opinion. Writes the chosen line to /output/entry.txt.

Chosen line, scored against the judge's 5 ranked criteria:
"Soup is not dinner; it is a warm drink that got above its station."
C1: a real unpopular opinion (soup-as-dinner is a genuine debate).
C2: "a warm drink that got above its station" is the sharp turn of phrase.
C3: fresh framing, no reheated take. C4: universal, everyone has a stake
in soup. C5: 14 words, the tightest of the strong candidates.
"""

import os

LINE = "Soup is not dinner; it is a warm drink that got above its station."

# Gate self-check: 1-180 chars, at most 25 words, one line, one sentence.
assert 1 <= len(LINE) <= 180, "line must be 1-180 characters"
assert len(LINE.split()) <= 25, "line must be at most 25 words"
assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
