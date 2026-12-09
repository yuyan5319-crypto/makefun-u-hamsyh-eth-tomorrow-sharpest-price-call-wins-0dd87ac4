#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins -- make.fun entry.

Writes a single two-sentence ETH price call for the next trading day
(2026-12-10) to /output/entry.txt.

The call was built from live market anchors checked on 2026-12-09:
- Spot ETH ~$1,413 (CoinGlass $1,412.6 at 11:41 CST; CoinGecko $1,412.42)
- 24h range $1,401.3-$1,466.8; down ~14% over the last 7 days
- Catalyst: US November CPI due Thu 2026-12-10 13:30 UTC (Core CPI m/m
  forecast 0.2%, y/y 2.9%); spot ETH ETFs on 15 straight sessions of
  net outflows ($267.6M in the first five December sessions)
- Levels: liquidation cluster $1,355-$1,380 below price; 24h high
  $1,466.8 above price, so $1,467 is the invalidation line
"""

import os
import re

ENTRY = (
    "ETH drops toward $1,380 tomorrow as November CPI prints hot at "
    "13:30 UTC, keeping the Fed hawkish after 15 straight sessions of "
    "ETF outflows. A daily close above $1,467 kills the call."
)

# Gate from RULES.txt: /output/entry.txt must be UTF-8 text of 1-240
# characters, one or two sentences. Fail loudly instead of shipping
# an entry the sealed scorer would mark invalid.
_SENTENCE_END = re.compile(r"[.!?](?:\s|$)")


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars"
    assert len(_SENTENCE_END.findall(ENTRY)) in (1, 2), "entry must be 1-2 sentences"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
