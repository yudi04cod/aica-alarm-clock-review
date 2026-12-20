import os

LINE = (
    "Five stars: screams like a smoke alarm with abandonment issues, "
    "then forgives me every nine minutes in couples therapy."
)

assert len(LINE) <= 140
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
