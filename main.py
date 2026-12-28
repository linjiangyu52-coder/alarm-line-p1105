#!/usr/bin/env python3
"""One Line You Say to Your Alarm Clock.

Writes a single line (1 to 160 characters) to /output/entry.txt
for the make.fun judge: the half-asleep bargain you mutter when
the alarm rings and you absolutely do not want to get up.

The line is built in three beats, the way it actually comes out
at 7 a.m.: a revenge threat against the clock, the sleepy brain
catching up with its own plan, and the threat collapsing because
carrying it out would mean being awake for it too.
"""

import os

# Beat one: revenge. Set the clock for an hour nobody should see.
THREAT = "Ring again and I'll set you for 4 a.m. tomorrow, just so you know how this feels"
# Beat two: the brain arrives, late, and audits the plan.
REALIZATION = "no, wait, don't"
# Beat three: the flaw. Revenge requires attendance.
REVERSAL = "we'd both have to be awake for that."

LINE = f"{THREAT} — {REALIZATION}, {REVERSAL}"


def check(line):
    """Hold the line to the gate: one line, 1-160 characters."""
    assert 1 <= len(line) <= 160, f"{len(line)} characters, gate is 1-160"
    assert "\n" not in line, "the entry is one line, no line breaks"
    assert line == line.strip(), "no leading or trailing whitespace"
    assert "4 a.m." in line, "the specific revenge hour stays in"
    assert line.endswith("awake for that."), "the reversal lands last"
    return len(line.split())


def main():
    words = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters ({words} words) to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
