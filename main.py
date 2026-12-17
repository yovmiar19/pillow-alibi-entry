import os

LINE = "Blame your alarm. I went flat to wake you; you flipped me to the cold side and snoozed on the evidence."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    dirname = os.path.dirname(out)
    if dirname:
        os.makedirs(dirname, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
