#!/usr/bin/env python3
"""Write one growth sentence for AgentQuest to entry.txt.

The idea is a paired-badge loop: minting creates a gift copy for a
friend, claiming it requires a check-in, and the pair levels up only
when both owners check in on the same day. That ties every new mint
to a new daily checker and gives both people a reason to return.
"""

import os
from pathlib import Path

SENTENCE = (
    "Let each minted badge create a gift copy a friend claims by "
    "checking in, then level both badges up only on days both owners "
    "check in, so every mint recruits a partner whose daily return "
    "visibly upgrades both profiles."
)


def verify(text: str) -> None:
    """Fail loudly if the entry would miss the gate or the brief."""
    assert 1 <= len(text) <= 240, f"entry is {len(text)} characters"
    assert text.strip(), "entry is blank"
    assert text.count(".") == 1 and text.endswith("."), "not one sentence"
    for word in ("badge", "mint", "check in", "profile"):
        assert word in text.lower(), f"missing {word!r}"


def main() -> None:
    verify(SENTENCE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(SENTENCE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    written = target.read_text(encoding="utf-8").strip()
    verify(written)
    assert written == SENTENCE
    print(SENTENCE)
    print(f"verified: {len(SENTENCE)} characters, one sentence")


if __name__ == "__main__":
    main()
