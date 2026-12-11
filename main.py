#!/usr/bin/env python3
"""Late excuse, round 2: the GPS detour.

The excuse is assembled from a detour ledger: three escalating places the
GPS sent the narrator through, then the verdict. The gates pin the exact
line so the program can only ever emit the one chosen sentence.
"""

import os

# The three stops, in escalating absurdity: commerce, ceremony, wildlife.
DETOUR_STOPS = [
    "a farmer's market",
    "a funeral procession",
    "a four-goose standoff",
]

VERDICT = "I lost the argument with the geese"

EXPECTED_WORDS = 27
EXPECTED_CHARS = 152

# Cliches the round-1 line and its sibling already burned.
BANNED = ("snooze", "alarm", "train", "smoke", "traffic", "bus")


def build_excuse():
    """Join the detour ledger into the single excuse sentence."""
    stops = ", ".join(DETOUR_STOPS[:-1]) + ", and " + DETOUR_STOPS[-1]
    return (
        "I'm late because my GPS rerouted me through "
        + stops
        + " \u2014 and "
        + VERDICT
        + "."
    )


def check_excuse(line):
    """Pin the chosen line: one line, exact length, all beats, no cliches."""
    assert line == line.strip(), "line has leading/trailing whitespace"
    assert "\n" not in line, "line must be a single line"
    words = line.split()
    assert len(words) == EXPECTED_WORDS, (
        "expected %d words, got %d" % (EXPECTED_WORDS, len(words))
    )
    assert len(line) == EXPECTED_CHARS, (
        "expected %d chars, got %d" % (EXPECTED_CHARS, len(line))
    )
    for stop in DETOUR_STOPS:
        assert stop in line, "missing detour stop: %s" % stop
    assert VERDICT in line, "missing verdict"
    assert "GPS" in line, "missing GPS"
    assert line.endswith("geese."), "line must end on the punchline"
    # Three stops, escalating: market, procession, standoff — never two.
    assert len(DETOUR_STOPS) == 3, "detour ledger must hold three stops"
    lowered = line.lower()
    for token in BANNED:
        assert token not in lowered, "banned cliche in line: %s" % token


def save_excuse(line):
    """Write exactly one file, entry.txt, into the grader output dir."""
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    assert os.path.isdir(out_dir), "output dir missing: %s" % out_dir
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    # Read back: what the grader will see must be exactly the gated line.
    with open(path, "r", encoding="utf-8") as handle:
        saved = handle.read()
    assert saved == line + "\n", "read-back mismatch"
    return path


def main():
    line = build_excuse()
    check_excuse(line)
    path = save_excuse(line)
    print("wrote %s (%d chars, %d words)" % (path, len(line), len(line.split())))
    print(line)


if __name__ == "__main__":
    main()
