import os

# Why this line: the pillow's alibi turns on two concrete, funny details --
# it "went flat" trying to wake the sleeper, who then flipped it to the
# cold side (the classic half-asleep move) and "snoozed on the evidence",
# so the blame lands on the alarm/sleeper, not the pillow. Short, visual,
# and it reads as one complete excuse in a single breath.
LINE = "Blame your alarm. I went flat to wake you; you flipped me to the cold side and snoozed on the evidence."

# Gate is max 160 characters; fail loudly instead of submitting over-length.
assert len(LINE) <= 160, f"LINE is {len(LINE)} chars, over the 160-char gate"

def write_output(out_path):
    """Write the single alibi line (plus trailing newline) to out_path."""
    dirname = os.path.dirname(out_path)
    if dirname:
        os.makedirs(dirname, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    write_output(out)

if __name__ == "__main__":
    main()
