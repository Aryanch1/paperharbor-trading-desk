---
name: paperharbor-simulate
description: Play a paper trade idea forward many times from stated win rate and payoff assumptions, and show the spread of outcomes. Use to see risk before approving.
---

# paperharbor-simulate: Ten Thousand Tomorrows

Play a paper trade idea forward many times from stated win rate and payoff assumptions, and show the spread of outcomes. Use to see risk before approving.

Run the local tool first, then explain the result in plain words:

```bash
python3 paperharbor-simulate/simulate.py --help
```

House rules that never bend:

- Paper only. No broker is connected, no real order is placed, and no real money moves.
- A person approves every paper trade by typing its symbol. Nothing runs on its own.
- Buying only in this desk. No short selling, no leverage, no options.
- Daily bars only. A plan made after the close is for the next day, never a day trade.
- State every assumption behind a number. A backtest flatters: markets that survived look better than the full past did.
- This is learning and research software, not financial advice.
