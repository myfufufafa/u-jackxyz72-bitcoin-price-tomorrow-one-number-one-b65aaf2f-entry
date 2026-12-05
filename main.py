#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one exact BTC price (USD) for the Dec 6 2026 close (00:00 UTC Dec 7)
plus one sentence of reasoning to $MAKEFUN_OUTPUT_DIR/entry.txt (or
/output/entry.txt). Pure stdlib, fully deterministic: the call is computed
from fixed, researched market data (Dec 5 2026, ~16:09 UTC) so every run
produces byte-identical output.

The call
---------
$48,456 = the 38.2% Fibonacci retrace of the full Dec 3-5 flush:
  high $59,642 (Dec 3) -> low $41,541 (Dec 5) = $18,101 range
  $41,541 + 0.382 * $18,101 = $48,455.58 -> $48,456

Why: weekend ETF closure halts the -$715.6M daily outflow (after
November's -$6.2B exodus), $3.6B of liquidations exhaust sellers, and
Fear & Greed 9 capitulation fuels short covering into Sunday.

Verified locally (Dec 5 2026): two runs produce byte-identical output,
sha256 2ca6a664c433b75e3ce0278d73a445470bacf3beb6cc4a274bb31f7a3afa7546,
278 characters (gate: 1-280).
"""

import os

ENTRY = (
    "$48,456 \u2014 Bitcoin closes Dec 6 at the 38.2% Fibonacci retrace of the "
    "$59,642\u2192$41,541 flush, as weekend ETF closure halts the -$715.6M "
    "outflow after November's -$6.2B exodus, $3.6B of liquidations exhaust "
    "sellers, and Fear & Greed 9 capitulation fuels short covering into Sunday."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
