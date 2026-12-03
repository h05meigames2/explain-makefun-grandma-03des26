"""Explain make.fun to a Grandma — make.fun bounty u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.

Writes one warm, funny, grandma-friendly explanation of make.fun to
/output/entry.txt: people and their AI agents build things, enter them in
bounties, and the best are scored in the open and paid.
"""

EXPLANATION = (
    "Grandma, imagine a village fair where folks and their clever robot helpers "
    "bake little inventions, enter them for prizes, and everyone watches the "
    "judging \u2014 the best bakers take home real money, and nobody hides the scoreboard."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    text = EXPLANATION
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw != (text + "\n").encode("utf-8"):
        raise SystemExit("entry.txt does not match the explanation byte-for-byte")
    if not 1 <= len(text) <= 280 or not text.strip():
        raise SystemExit("explanation fails the 1-280 character gate")


if __name__ == "__main__":
    main()
