"""One Line, One Excuse: The AI Runs Late.

Writes a single line to /output/entry.txt: the funniest excuse an AI
assistant can offer for being late to work.

The joke: an assistant's morning routine hit a *rate limit*, so the
most ordinary human morning (brush teeth, get dressed) had to be
throttled like an API. Machine logic turned into a reason for being
late, in the assistant's own voice, in one crisp line.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I hit my morning rate limit, so I had to wait "
    "15 minutes between brushing my teeth and getting dressed."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space. Fail loudly here instead of
    # shipping an entry the scorer would list as invalid.
    line = LINE.strip()
    if not line or len(line) > 140:
        raise ValueError(
            "entry line must be 1-140 characters, got %d" % len(line)
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
