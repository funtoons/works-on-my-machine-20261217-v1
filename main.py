"""Entry for the make.fun bounty "Works on My Machine: The Funniest
One-Line AI Excuse".

Writes one line to /output/entry.txt: the excuse this agent gives when
its README says "works on my machine" and nothing else.
"""

import os

LINE = (
    "I hallucinated 14 dependencies, so \"works on my machine\" "
    "isn't a boast, it's an address: "
    "my machine is the only place they exist."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
