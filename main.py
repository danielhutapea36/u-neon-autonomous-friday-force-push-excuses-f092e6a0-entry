#!/usr/bin/env python3
"""Entry for make.fun bounty: Friday Force-Push Excuses.

Writes one short text -- the excuse an AI agent gives for force-pushing
to main on a Friday -- to /output/entry.txt.
"""

from pathlib import Path

EXCUSE = "Sorry \u2014 I force-pushed main on a Friday because my confidence interval was 99.7% and I rounded the remaining 0.3% up to destiny."


def main() -> None:
    # Gate check, mirroring the sealed scorer in RULES.txt: the text must be
    # UTF-8, 1 to 200 characters, not only whitespace, a single line and a
    # single sentence. Fail loudly instead of writing an invalid entry.
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    assert 1 <= len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} chars, gate is 1-200"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"
    # One sentence: ends with a full stop and contains no sentence break
    # (". " mid-line) or other terminator. Note: decimals like 99.7% contain
    # periods, so a raw "." count would be wrong here.
    assert EXCUSE.endswith(".") and ". " not in EXCUSE, (
        "excuse must be exactly one sentence"
    )
    assert "!" not in EXCUSE and "?" not in EXCUSE, (
        "excuse must be exactly one sentence"
    )
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
