#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins -- round 2 polish entry.

Round 1 ranked 1952 of 2394 (score 405427) with a supermarket-queue tip.
Its neighbours were laundry-chair, bin-liner and save-before-rent tips, so
all four of those angles are banned below. Three fresh candidates were
drafted in-session for this polish:

  A. "TIP: At a hotel, ask for a room ending in 01 -- first off the lift,
     last to hear the ice machine, and the corridor walk you skip nightly
     is 200 steps you never respawn."
     Rejected: the "win" is only saved steps, the weakest payoff of the
     three, and room-numbering luck is not really in the player's control.

  B. "TIP: Board last carrying only a backpack -- the bins will be full,
     the crew will gate-check it free, and you skip 25 minutes standing
     in the jet bridge like zone 4 was a rank worth defending."
     CHOSEN: a real, repeatable win (a free checked bag plus no queueing)
     bought by deliberately losing the boarding race -- the exact
     inversion a loading screen would teach. Concrete numbers (25
     minutes, zone 4), unmistakable TIP: frame, punchline on the last
     words, and nobody else's angle: airports, not supermarkets.

  C. "TIP: Text 'running 10 late' when you are 20 late, then arrive in
     12 -- you become the only person in the group chat who beat their
     own estimate."
     Rejected: funny, but it is a social trick rather than a win you
     collect, and "running late" texting is a well-worn joke shelf.

The program pins candidate B behind real gates (format, length, beat
order, banned generic filler, banned round-1 and neighbour angles),
writes it to entry.txt under $MAKEFUN_OUTPUT_DIR (fallback ./entry.txt),
reads it back byte-exact, and prints it. Stdlib only, deterministic.
"""

import os
import sys

ENTRY = (
    "TIP: Board last carrying only a backpack \u2014 the bins will be full, "
    "the crew will gate-check it free, and you skip 25 minutes standing "
    "in the jet bridge like zone 4 was a rank worth defending."
)

BANNED_GENERIC = (
    "pro tip",
    "life hack",
    "trust me",
    "you won't believe",
    "game changer",
    "thank me later",
    "always remember",
    "never forget",
)

# Round-1 entry angle plus the three neighbour angles seen around it.
BANNED_ANGLES = (
    "supermarket",
    "queue behind",
    "trolley",
    "laundry",
    "chair",
    "bin liner",
    "bin-liner",
    "rent",
    "save before",
)

# The joke must land its beats in this order: move, mechanism, payoff.
BEATS = (
    "Board last",
    "backpack",
    "bins will be full",
    "gate-check it free",
    "25 minutes",
    "jet bridge",
    "zone 4",
    "rank worth defending",
)


def check(entry: str) -> None:
    """Raise AssertionError unless every gate on the chosen line holds."""
    assert entry.startswith("TIP: "), "loading-screen frame must open it"
    assert "\n" not in entry, "one line only"
    assert entry.count(".") == 1 and entry.endswith("."), "one sentence"
    words = entry.split()
    assert 25 <= len(words) <= 45, f"word count {len(words)} out of range"
    assert 120 <= len(entry) <= 220, f"char count {len(entry)} out of range"
    # Pinned exact size: any silent edit to the line must fail loudly.
    assert len(words) == 37, f"pinned at 37 words, got {len(words)}"
    assert len(entry) == 190, f"pinned at 190 chars, got {len(entry)}"
    # The two numbers carry the specificity; each must appear exactly once.
    assert entry.count("25 minutes") == 1
    assert entry.count("zone 4") == 1
    assert entry.count("\u2014") == 1, "exactly one em-dash pivot"
    lowered = entry.lower()
    for phrase in BANNED_GENERIC:
        assert phrase not in lowered, f"generic filler banned: {phrase}"
    for angle in BANNED_ANGLES:
        assert angle not in lowered, f"round-1/neighbour angle banned: {angle}"
    positions = [entry.index(beat) for beat in BEATS]
    assert positions == sorted(positions), "beats must land in order"
    assert entry.endswith("rank worth defending."), "punchline closes it"
    assert any(ch.isdigit() for ch in entry), "needs a concrete number"


def main() -> int:
    check(ENTRY)
    payload = (ENTRY + "\n").encode("utf-8")
    # 190 chars but 193 bytes: the em-dash is 3 UTF-8 bytes, plus newline.
    assert len(payload) == 193, f"pinned at 193 bytes, got {len(payload)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(payload)
    with open(path, "rb") as fh:
        assert fh.read() == payload, "entry.txt read-back must be byte-exact"
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
