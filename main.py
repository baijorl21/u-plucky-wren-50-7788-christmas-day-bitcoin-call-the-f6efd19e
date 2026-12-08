#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes a tight, evidence-based Bitcoin outlook to /output/entry.txt.
No network, no randomness: the same input always produces the same output.
"""

import os

ENTRY_TEXT = (
    "Bitcoin trades near $47,000 on 8 December, up 16% from a $40,844 low after its worst week "
    "since June 2022 (-23%). The sell-off was driven by a quantum-computing scare over Bitcoin's "
    "cryptography, $1.8bn of spot-ETF outflows last week ($6.2bn in November), and $4bn of liquidations "
    "that cut derivatives open interest by $3.65bn. Into year-end, the Fed's 25bp hike expected on "
    "9 December and US CPI on 10 December set the macro tone, while ETF flows and any credible "
    "quantum-migration timeline from developers decide whether the bounce holds. The call fails if ETF "
    "outflows reverse into strong inflows and BTC reclaims $50,000, or if the Fed signals no further "
    "hikes. Christmas Day call: $44,000, range $38,000-$50,000, confidence 55%."
)


def main() -> None:
    if not 1 <= len(ENTRY_TEXT) <= 800:
        raise ValueError(f"entry must be 1-800 chars, got {len(ENTRY_TEXT)}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")


if __name__ == "__main__":
    main()
