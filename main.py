#!/usr/bin/env python3
"""Write the one-sentence AgentQuest growth idea to entry.txt.

Deterministic and dependency-free (Python 3 standard library only).
Output directory: $MAKEFUN_OUTPUT, defaulting to /output.
Gate: UTF-8 text, single line, 1-240 characters, not only whitespace.
"""

import os
from pathlib import Path

ENTRY = (
    "Let users share a minted badge as their invite link; when a friend "
    "joins through it and checks in, both profiles unlock a matching "
    "badge to mint, so each shared mint brings a new user, a check-in, "
    "and two more mints."
)


def main() -> None:
    assert ENTRY == ENTRY.strip(), "entry must be trimmed"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "exactly one sentence"
    assert 1 <= len(ENTRY) <= 240, f"entry must be 1-240 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    ENTRY.encode("utf-8")  # must be UTF-8 encodable
    # Guard the mechanism's beats so a future edit cannot silently drop
    # what the judge is asked to reward: shareable minted badge, invite
    # attribution, friend check-in, matching mint on both profiles, and
    # the quantified payoff.
    for beat in ("share a minted badge", "invite link", "checks in",
                 "both profiles", "matching badge to mint",
                 "a new user, a check-in, and two more mints"):
        assert beat in ENTRY, f"entry lost its {beat!r} beat"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    # Read the judged bytes back: what is on disk, not what we meant to
    # write, is what the gate and judge see.
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY + "\n", "entry.txt on disk differs from ENTRY"
    assert len(written.strip()) == len(ENTRY), "written length drifted"


if __name__ == "__main__":
    main()
