---
name: paperharbor-scan
description: Scan daily price bars you supply for paper trade setups across five plain rules, and rank what deserves a closer look. Use at the start of a paper trading day.
---

# paperharbor-scan: Morning Scan

Scan daily price bars you supply for paper trade setups across five plain rules, and rank what deserves a closer look. Use at the start of a paper trading day.

Run the local tool first, then explain the result in plain words:

```bash
python3 paperharbor-scan/scan.py --help
```

House rules that never bend:

- Paper only. No broker is connected, no real order is placed, and no real money moves.
- A person approves every paper trade by typing its symbol. Nothing runs on its own.
- Buying only in this desk. No short selling, no leverage, no options.
- Daily bars only. A plan made after the close is for the next day, never a day trade.
- State every assumption behind a number. A backtest flatters: markets that survived look better than the full past did.
- This is learning and research software, not financial advice.
