"""Rewrite of the Best AI Shorts Formula entry.

This module emits the winning formula as a single text file. It pins
down three repeatable locks for a sub-60-second AI Short — the opening
hook, the caption system, and the retention beat map — and shows them
working beat by beat on the example Short "I Let My AI Farm a Testnet
While I Slept": a 06:00 alarm, a balance that moved overnight, the
agent's 02:00 / 03:30 / 05:00 moves, the one thing that failed, and
the balance plus the question tomorrow's Short answers. The locks
then carry across the series, and the tool chain (CapCut + 11Labs,
9:16, cuts every 1.5 s) is fixed so the formula can be rerun tomorrow.

The output is fully deterministic: no network calls, no clock reads,
no randomness, so repeated runs produce identical bytes. The formula
text itself is fixed: any edit to it must keep the value byte-for-byte
identical, or the saved entry no longer matches the winning sentence."""

from hashlib import sha256
from os import environ, makedirs
from pathlib import Path

WINNING_FORMULA = (
    "HOOK 0-2s 6:00 alarm+balance moved, 'I slept. "
    "My AI didn't.' Loop win/loss? CAPS word-by-word "
    "bold white, yellow $=payoff, bottom. BEATS 8 2:00 "
    "buy 14 3:30 sell 20 5:00 stake 24 fail, rehook "
    "8,24; 28 balance+tomorrow Q. Alarm loop; series "
    "same locks. CapCut+11Labs 9:16 cut 1.5s.")


def _check_gate(text):
    """Refuse text that breaks the bounty gate."""
    size = len(text)
    if size < 1 or size > 280:
        raise SystemExit(f"entry is {size} chars, gate allows 1-280")
    if not text.strip():
        raise SystemExit("entry has no non-whitespace content")


def _destination():
    """Resolve where entry.txt goes from the environment."""
    folder = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def emit():
    """Validate the formula, write it, and report what was saved."""
    _check_gate(WINNING_FORMULA)
    target = _destination()
    makedirs(target.parent, exist_ok=True)
    payload = WINNING_FORMULA.encode("utf-8")
    target.write_bytes(payload)
    digest = sha256(payload).hexdigest()
    print(f"saved {target}: {len(WINNING_FORMULA)} chars, "
          f"{len(payload)} bytes, sha256 {digest}")


if __name__ == "__main__": emit()
