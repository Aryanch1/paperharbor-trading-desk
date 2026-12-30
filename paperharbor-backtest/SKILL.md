---
name: paperharbor-backtest
description: Replay a buying rule over daily bars you supply and report trades, win rate, and worst drawdown with the flattering parts named. Use before trusting any setup.
---

# paperharbor-backtest: History Check

Replay a buying rule over daily bars you supply and report trades, win rate, and worst drawdown with the flattering parts named. Use before trusting any setup.

Run the local tool first, then explain the result in plain words:

```bash
python3 paperharbor-backtest/backtest.py --help
```

House rules that never bend:

- Paper only. No broker is connected, no real order is placed, and no real money moves.
- A person approves every paper trade by typing its symbol. Nothing runs on its own.
- Buying only in this desk. No short selling, no leverage, no options.
- Daily bars only. A plan made after the close is for the next day, never a day trade.
- State every assumption behind a number. A backtest flatters: markets that survived look better than the full past did.
- This is learning and research software, not financial advice.
