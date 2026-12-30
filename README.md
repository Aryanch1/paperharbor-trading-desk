# PaperHarbor Trading Desk

A Claude skill pack by Aryanmouli Cherupalli.

Seven original skills that run a paper trading desk inside Claude Code: a morning scan over daily bars you supply, a shelf of five plain buying rules, a history check that names how backtests flatter, ten thousand simulated tomorrows from assumptions you state, a risk desk with hard limits, and an approval gate that seals every paper order until a person types its symbol. A head trader conversation ties the desks together: scan first, check history, simulate, size the risk, then stop and wait for you.

Paper only. No broker is connected and no real money moves. Buying only, daily bars only, plans made after the close are for the next day. Many days have no setup, and the scan says so plainly.

Free and MIT licensed. No signup and no API key. The tools are plain Python 3.8 or newer, run on your own machine, and work offline on price bars you provide.

## What is inside

| Command | What you get |
| --- | --- |
| `/paperharbor-scan` | Morning Scan: setups across five rules, ranked |
| `/paperharbor-strategies` | Strategy Shelf: breakout, pullback, mean reversion, liquidity sweep, long term |
| `/paperharbor-backtest` | History Check: trades, win rate, worst drawdown |
| `/paperharbor-simulate` | Ten Thousand Tomorrows: outcome spread from stated assumptions |
| `/paperharbor-risk` | Risk Desk: position size inside hard limits |
| `/paperharbor-approve` | Approval Gate: sealed paper orders, human typed symbol |
| `/paperharbor-help` | Every command in one place |

## Quick start

Copy the `paperharbor-*` folders into your skills folder, keeping them next to each other. Or run the tools directly on invented demo data:

```bash
python3 paperharbor-scan/scan.py --symbol DEMO
python3 paperharbor-strategies/strategies.py breakout
python3 paperharbor-backtest/backtest.py
python3 paperharbor-simulate/simulate.py --win-rate 0.45
python3 paperharbor-risk/risk.py --entry 100 --stop 95 --target 110
python3 paperharbor-approve/approve.py --symbol DEMO
python3 paperharbor-approve/approve.py --symbol DEMO --type-symbol DEMO
```

To use your own bars, pass comma separated daily closes, oldest first, to the scan and history check. Prices you download stay on your machine; nothing here uploads them.

## Desk limits

The defaults are a 10,000 paper account, at most 1 percent risk per trade, and at most 5 paper trades open at once. The risk desk refuses plans outside those limits, and the approval gate refuses any order whose numbers changed after sealing.

## Honest limits

Backtests flatter: markets well known today are known because they did well, and past results do not tell you what happens next. Simulations are arithmetic on assumptions you state, not predictions. Strategy rules here are original wording based on public ideas; nobody endorsed them. This is software for learning and research, not financial advice.

Example symbols and numbers in the tools and tests are invented.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

The suite runs offline on invented data.

MIT licensed. Copyright (c) 2026 Aryanmouli Cherupalli.
