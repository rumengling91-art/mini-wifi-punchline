"""Wi-Fi password punchline: the password is literally "password", so a hacker
who gets in has at least been spared the indignity of feeling clever."""

import os

ENTRY = "The Wi-Fi password is 'password' — I figured if a hacker gets in, the least I can do is not make them feel clever."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Strip any accidental surrounding whitespace so the handed-in line is
    # exactly the entry, with no trailing newline or spaces.
    text = ENTRY.strip()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
