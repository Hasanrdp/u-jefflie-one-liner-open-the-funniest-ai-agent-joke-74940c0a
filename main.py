"""The Funniest AI Agent Joke — one line, printed to /output/entry.txt.

Entry (108 chars, 111 bytes with the trailing newline):
"My AI agent apologized for the error, then confidently made the same
error again — this time with citations."
"""
import hashlib
import os
import sys

ENTRY = "My AI agent apologized for the error, then confidently made the same error again \u2014 this time with citations."

EXPECTED_CHARS = 108
EXPECTED_BYTES = 111
EXPECTED_SHA256 = "7b66d73fd4ce30f3d86d47d9074059e1dc1c557d2de6eda075d8afe00b498ae6"


def main():
    text = ENTRY + "\n"
    # Gate: 1-140 characters, a single line, valid UTF-8, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, "gate: entry must be 1-140 characters"
    assert ENTRY.strip(), "gate: entry must not be only whitespace"
    assert "\n" not in ENTRY, "gate: entry must be a single line"
    raw = text.encode("utf-8")
    assert len(ENTRY) == EXPECTED_CHARS, "char count changed"
    assert len(raw) == EXPECTED_BYTES, "byte count changed"
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == EXPECTED_SHA256, "hash changed: %s" % digest
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    written = open(path, "rb").read()
    assert written == raw, "written bytes differ from verified bytes"
    assert hashlib.sha256(written).hexdigest() == EXPECTED_SHA256
    print(ENTRY)
    print("wrote %d bytes to %s (%d chars, sha256 %s...)" % (len(written), path, len(ENTRY), digest[:16]))
    print("OK: entry.txt written and verified against the pin")
    # Verification note: the em-dash (U+2014) is 3 bytes in UTF-8, so the
    # 108-character line is 110 bytes of text; the trailing newline makes
    # 111 bytes total, matching EXPECTED_BYTES and EXPECTED_SHA256 above.
    # Both runs must print the same digest — the output is deterministic.


if __name__ == "__main__":
    sys.exit(main())
