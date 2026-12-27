"""Museum Exhibit With a Lid: one-line fridge complaint for make.fun.

Revision note: the first draft said "at this point I'm not storing
leftovers"; tightened to "anymore" and added "and a hum" so the fridge's
own voice lands in the punchline, not just the museum premise.
"""

import os

# Gate: one line, 142 characters, written to /output/entry.txt.
ENTRY = (
    "I've preserved your unlabeled container since October — I'm not "
    "storing leftovers anymore, I'm curating a museum exhibit with a "
    "lid and a hum."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
