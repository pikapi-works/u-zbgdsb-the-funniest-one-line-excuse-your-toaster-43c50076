"""
Why this toaster excuse works, in my own words.

The brief asks for a specific toaster with a specific
grudge, concrete detail first, punchline in the back
half, and generic accident jokes lose. Dana is named,
so the excuse is an accusation, not an apology. The
frozen bagel is the first crime: thick, icy, never
meant to toast evenly. Cranking the dial to 6 is the
second crime, the setting every toaster knows means
charcoal, and leaving for a shower is the third, the
abandonment that guaranteed nobody would rescue it.
"I finished the job" is the revenge symmetry: Dana
gave impossible orders and vanished, the toaster
obeyed them completely and literally. The hammer,
"Check the smoke alarm.", sends Dana to the evidence
and implies the alarm already has its own testimony.
No sorry appears anywhere, because this toaster feels
none and the brief rewards that petty conviction.
I rejected crumb-tray complaints and dial-blaming
variants that let Dana off too easily.
The gate is 160 characters; this line is 118.
Determinism: a fixed literal, one newline, identical
bytes on every run, with no external input whatsoever.

Revision audit: checking TEXT once more, it runs 118
characters against the 160-character gate. Dana, the
frozen bagel, dial at 6 and the shower all survived,
and the hammer still says "Check the smoke alarm."
"""

import os

TEXT = "Dana, you shoved in a frozen bagel, cranked me to 6, and left for a shower; I finished the job. Check the smoke alarm."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT + "\n")
