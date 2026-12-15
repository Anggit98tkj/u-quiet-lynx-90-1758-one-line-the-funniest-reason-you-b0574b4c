import os
from pathlib import Path

ENTRY = "Sorry, I got locked in a staring contest with my cat and blinking first would have made her my landlord."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
