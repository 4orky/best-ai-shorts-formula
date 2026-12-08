"""Best AI Shorts Formula entry: LOCK HOOK, CAPTION & RETENTION.

The program writes one text to /output/entry.txt. The text is the entry
itself: a compact, repeatable formula for AI Shorts of 60 seconds or
under — a hook template for the first two seconds, a caption system, a
second-by-second retention beat map, and the exact tool chain — applied
beat by beat to the example Short "I Let My AI Farm a Testnet While I
Slept" (06:00 alarm + overnight balance move; the agent's 02:00, 03:30
and 05:00 moves, one line each; the one thing that went wrong; the
balance now and the question tomorrow's Short answers), ending with how
the three locks carry from one Short to the next in a series.

No network, no clock, no randomness: two runs write the same bytes.
"""

import hashlib
import os

ENTRY = (
    "HOOK 0-2s 6:00 alarm+balance moved, 'I slept. My AI didn't.' "
    "Loop win/loss? CAPS word-by-word bold white, yellow $=payoff, "
    "bottom. BEATS 8 2:00 buy 14 3:30 sell 20 5:00 stake 24 fail, "
    "rehook 8,24; 28 balance+tomorrow Q. Alarm loop; series same "
    "locks. CapCut+11Labs 9:16 cut 1.5s."
)


def run():
    """Write the entry text and check it against the gate."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = os.path.join(out_dir, "entry.txt")
    blob = ENTRY.encode("utf-8")
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit("entry is %d chars, gate allows 1-280" % len(ENTRY))
    if ENTRY.strip() == "":
        raise SystemExit("entry is only whitespace")
    if os.path.isdir(out_dir) is False:
        os.makedirs(out_dir)
    with open(target, "wb") as handle:
        handle.write(blob)
    print("saved %s: %d chars, %d bytes, sha256 %s"
          % (target, len(ENTRY), len(blob), hashlib.sha256(blob).hexdigest()))


if __name__ == "__main__":
    run()
