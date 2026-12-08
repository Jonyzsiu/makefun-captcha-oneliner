"""Funniest CAPTCHA One-Liner.

Entry for make.fun bounty
u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.

The bounty wants a program that writes the single funniest line a
CAPTCHA challenge could say to a human proving they are not a robot,
at most 200 characters, to /output/entry.txt. A judge model compares
entries head-to-head.

The line is written in the machine's own voice: fake-polite, faintly
suspicious, and smug about its tiny bit of power. The joke lands on
the first read — the CAPTCHA itself brags that the robots already
finished the very test it is asking the human to do, and then rushes
the human along. No warm-up, no second line, no padding.

Why this angle: most robot jokes are told by the human about the
machine. This one flips it — the machine is the speaker, the human is
the suspect, and the machine cannot resist gloating that its own kind
beat the test in 0.4 seconds. The em dash sets up the brag, and the
"please hurry" is the fake politeness the brief asks for.

The program self-checks the gate before writing: the sealed scorer
only accepts UTF-8 text of 1 to 200 characters, not only white space,
so the line is asserted to be a single non-blank line inside that
range. If the line ever broke the gate, the run would fail loudly
instead of submitting an invalid entry.
"""

import os

MAX_CHARS = 200


def build_line():
    """The one-liner, built from its two beats: the order, then the
    machine's smug brag that undercuts it."""
    order = "Prove you're human by clicking every traffic light"
    brag = "please hurry, the robots finished this in 0.4 seconds."
    return f"{order} \u2014 and {brag}"


LINE = build_line()


def gate_ok(line):
    """True when the line passes the competition's gate: 1-200 chars,
    one line, not only white space."""
    return (
        isinstance(line, str)
        and 1 <= len(line) <= MAX_CHARS
        and line.strip() != ""
        and "\n" not in line
    )


def main():
    assert gate_ok(LINE), "entry line fails the 1-200 char single-line gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
