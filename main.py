"""LOCKSMITH OF DREAMS: a one-line game pitch.

Entrypoint for make.fun competition
u-shino-pitch-a-game-in-one-line-a0014c57 (variant 3).

The program writes one original game pitch, no more than 140
characters, to /output/entry.txt. Pure standard library,
deterministic, no network at runtime.

Design note: the pitch is a spec-sheet line. It names the game, gives
a counted scope (100 locks) and a mechanic stack (pick the lock, choose
the door, beat the waking), and it conjures one concrete moment of
play: a lock that is someone else's dream, opened or left shut before
its owner wakes. It shares nothing with the two earlier variants
(a postman delivering living letters; a cartographer redrawing a
drowning archipelago): different profession, different world,
different verbs, different counted scope.
"""

import os
import sys

# The pitch: fixed text, 123 characters, one line.
PITCH = (
    "LOCKSMITH OF DREAMS: pick 100 locks that are other people's "
    "dreams, and choose which ones to open before their owners wake."
)

MAX_CHARS = 140


def pitch_passes_gate(text):
    """Return True only when the pitch meets every gate rule."""
    if not isinstance(text, str):
        return False
    if len(text) < 1 or len(text) > MAX_CHARS:
        return False
    if "\n" in text or "\r" in text:
        return False
    if not text.strip():
        return False
    if text != text.strip():
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def resolve_output_dir():
    """Pick the output directory from the environment, with fallbacks."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    chosen = os.environ.get("OUTPUT_DIR")
    if chosen:
        return chosen
    return "/output"


def main() -> int:
    """Validate the pitch against the gate, then write entry.txt."""
    if not pitch_passes_gate(PITCH):
        print("error: pitch does not meet the one-line gate",
              file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PITCH)
    print(f"wrote {len(PITCH)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
