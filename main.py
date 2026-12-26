import os

LINE = (
    "Sorry, I wasn't asleep — I was buffering. This meeting's been loading "
    "since Tuesday; please don't refresh me, I'll lose the one thought I had."
)

out = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
