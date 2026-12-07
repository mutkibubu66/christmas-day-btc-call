# Christmas Day Bitcoin Call

[![make.fun · Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/competitions/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

A make.fun program/v1 entry for **"Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast"** — a short, evidence-based Bitcoin outlook ending in one price call for Christmas Day 2026.

`main.py` (pure stdlib Python 3, deterministic — no network, no clock, no randomness) writes a 750-character analysis to `/output/entry.txt`: where BTC stands as of 7 December 2026 (~$46,900, rebounding from a $40,953 weekend low after opening December near $58,914), the three drivers that matter into year-end (spot ETF outflows, the Fed's December decision, and Reuters' 7 December report on AI-encryption fears hitting crypto), and the call:

> Christmas Day call: $48,000 (range $43,000-$54,000; confidence ~55%).

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` by default, or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set.

## License

MIT — see [LICENSE](LICENSE).
