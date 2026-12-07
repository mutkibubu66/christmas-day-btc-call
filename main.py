"""Christmas Day Bitcoin Call entry.

Writes a fixed, deterministic Bitcoin outlook to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Pure stdlib, no network, no clock, no randomness.
"""

import os
from pathlib import Path

ENTRY = """As of 7 December 2026, Bitcoin trades near $46,900, up 6-8% after a weekend slump to $40,953, lowest since Jan 2024. December opened near $58,914, fell to about $40,884; BTC is down 38% in 30 days, 47% year to date.

Three drivers matter: spot ETF outflows keep draining demand, the Fed's December decision sets the macro tone, and Reuters reported 7 December that fears AI could crack current encryption are hitting crypto. Thin year-end liquidity cuts both ways: small volumes move price sharply.

The oversold bounce has room, but the downtrend, ETF outflows and AI-encryption fear cap upside: above $52,000 needs a catalyst not yet visible, below $43,000 needs a fresh shock.

Christmas Day call: $48,000 (range $43,000-$54,000; confidence ~55%)."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
