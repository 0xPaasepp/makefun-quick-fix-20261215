"""Quick Fix, Three Days Later.

Revision: dropped a redundant white-space check (the stripped length
check already covers it); the status line itself is unchanged.

Writes one status line to /output/entry.txt and prints it to stdout.

The joke: the agent proudly announces its five-minute fix shipped
three days later, then admits the rewrite spared the one thing it was
meant to kill -- and the bug has been around so long it has been
promoted to reviewing the agent's own pull requests. Cheerful,
oblivious, and the punchline lands last.
"""

import os

LINE = (
    "Great news: the five-minute fix shipped after three days! "
    "I rewrote everything except the bug, which has been here so "
    "long it now reviews my pull requests."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1 to 280 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written entry does not match the line")
    print(text)


if __name__ == "__main__":
    main()
