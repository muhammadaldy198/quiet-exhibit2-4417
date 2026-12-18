"""Group chat reply, tight exhibit rebuild.

Gate: <=25 words, cap 280 chars.
Old exhibit lost tightness at 82 chars.
New line keeps Exhibit A, three HR files,
and the please-continue trap in 46 chars.
Bench 33 vs old 31, mothers 28.
Please-continue invites self-incrimination.
Three files means three separate problems.
"""
import os

LINE = "Exhibit A in three HR files. Please, continue."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
