#!/usr/bin/env python3
"""Emit the one-line BTC closing-price call for 7 December 2026.

The program keeps the forecast in a single constant, checks it against
the competition limits, and writes it to entry.txt in the chosen
output folder. It uses only the standard library and never touches
the network.
"""

import os
import sys
from pathlib import Path

FORECAST_TEXT = (
    "BTC closes at $48,118: the 684-BTC breakout above the $47,600 "
    "shelf holds its $48,091 retest while rejection at $48,737 caps "
    "the squeeze into pre-FOMC caution."
)
CALL_PRICE = "$48,118"
MAX_CHARS = 240
ENTRY_MODE = 0o644


def check_forecast(text):
    """Raise ValueError unless the forecast meets every limit."""
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("forecast text is not valid UTF-8") from exc

    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"forecast length {len(text)} is outside 1-{MAX_CHARS} characters"
        )

    if not text.strip():
        raise ValueError("forecast text must not be blank")

    mentions = text.count(CALL_PRICE)
    if mentions != 1:
        raise ValueError(
            f"call price {CALL_PRICE} must appear once, found {mentions}"
        )

    if "\n" in text or "\r" in text:
        raise ValueError("forecast must stay on one line")

    # One sentence: a closing period and no earlier ". " sentence break.
    if not text.endswith("."):
        raise ValueError("forecast must end with a period")
    if ". " in text[:-1]:
        raise ValueError("forecast must contain exactly one sentence")


def main():
    check_forecast(FORECAST_TEXT)

    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    with entry_path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(FORECAST_TEXT)
    os.chmod(entry_path, ENTRY_MODE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
