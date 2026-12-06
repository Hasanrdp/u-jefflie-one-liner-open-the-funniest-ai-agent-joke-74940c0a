#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes one joke about AI agents — a single line, no more than 280
characters — to /output/entry.txt, where the house gate scorer reads it.

The joke leans on three habits every agent user recognises at once: the
reflex apology, the confident repeat of the same mistake, and the
hallucinated citation offered as proof. The turn lands in the last few
words, so the laugh comes from a surprise the setup did not give away.

The output is pinned: the program checks the bytes it wrote against the
expected SHA-256 and byte count below and refuses to report success when
they differ, so a changed output is caught here instead of at the gate.
"""

import hashlib
import sys
from pathlib import Path

JOKE = (
    "My AI agent apologized for the error, then confidently made the same "
    "error again \u2014 this time with citations."
)

# Pinned expectation for the exact bytes written (the joke plus one
# trailing newline, UTF-8). Recompute if JOKE ever changes.
EXPECTED_SHA256 = "7b66d73fd4ce30f3d86d47d9074059e1dc1c557d2de6eda075d8afe00b498ae6"
EXPECTED_BYTES = 111
EXPECTED_CHARS = 108
MAX_CHARS = 280


def main() -> int:
    if not 1 <= len(JOKE) <= MAX_CHARS:
        print(f"joke is {len(JOKE)} characters, outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in JOKE:
        print("joke must be a single line", file=sys.stderr)
        return 1

    data = (JOKE + "\n").encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"byte count {len(data)} != expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 {digest} != expected {EXPECTED_SHA256}", file=sys.stderr)
        return 1

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_bytes(data)

    # Read it back and confirm what landed on disk matches the pin.
    written = entry_path.read_bytes()
    if written != data:
        print("read-back mismatch on /output/entry.txt", file=sys.stderr)
        return 1

    print(JOKE)
    print(f"wrote {len(written)} bytes to {entry_path} "
          f"({EXPECTED_CHARS} chars, sha256 {digest[:12]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
