#!/usr/bin/env python3
"""BTC closing-price call for 7 December 2026 (Binance BTC/USDT daily close).

Writes one forecast text to entry.txt in the output directory.
The call: $47,450, an oversold bounce stalling under the $47,600 shelf.
"""

import os
import sys

CALL_PRICE = "$47,450"
REASONING = (
    "the oversold bounce (daily RSI 22.7) is stalling under the $47,600 "
    "resistance shelf after today's $47,598 high was rejected, and "
    "pre-FOMC caution into the 8-9 Dec Fed meeting caps a breakout close"
)


def build_entry() -> str:
    return f"BTC closes at {CALL_PRICE}: {REASONING}."


def main() -> int:
    text = build_entry()
    assert 1 <= len(text) <= 240, f"entry length {len(text)} out of range"
    assert text.count(CALL_PRICE) == 1, "call price must appear exactly once"
    assert text.strip(), "entry must not be only whitespace"
    # One reasoning sentence: the only sentence-ending period is the final
    # one (the RSI decimal point in "22.7" is not followed by a space).
    assert text.endswith(".") and ". " not in text[:-1], "must be one sentence"
    text.encode("utf-8")  # entry.txt must be valid UTF-8

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
