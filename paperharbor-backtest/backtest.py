"""Replay a simple breakout style rule over supplied daily closes."""
import argparse, json
def backtest(closes, hold_days=10, stop_pct=5.0, target_pct=10.0):
    if len(closes)<40: raise ValueError("need at least 40 daily closes")
    if hold_days<1 or stop_pct<=0 or target_pct<=0: raise ValueError("hold, stop and target must be positive")
    trades=[]; i=20
    while i < len(closes)-1:
        prior_high=max(closes[i-20:i])
        if closes[i] > prior_high:
            entry=closes[i]; exit_price=None; reason="time"
            for j in range(i+1, min(len(closes), i+1+hold_days)):
                change=(closes[j]/entry-1)*100
                if change <= -stop_pct: exit_price,reason=closes[j],"stop"; i=j; break
                if change >= target_pct: exit_price,reason=closes[j],"target"; i=j; break
            if exit_price is None:
                j=min(len(closes)-1, i+hold_days); exit_price=closes[j]; i=j
            trades.append({"entry":round(entry,4),"exit":round(exit_price,4),
              "return_pct":round((exit_price/entry-1)*100,2),"exit_reason":reason})
        i+=1
    wins=[t for t in trades if t["return_pct"]>0]
    equity=100.0; peak=100.0; worst=0.0
    for t in trades:
        equity*=1+t["return_pct"]/100; peak=max(peak,equity); worst=min(worst,(equity/peak-1)*100)
    return {"trades":len(trades),"win_rate":round(len(wins)/len(trades),4) if trades else None,
      "total_return_pct":round(equity-100,2),"worst_drawdown_pct":round(worst,2),
      "trade_list":trades,
      "warning":"Backtests flatter. Surviving markets look better than the full past did. Past results do not tell you what happens next."}
DEMO=[100+((i*7)%13)-6+i*0.3 for i in range(120)]
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--closes"); p.add_argument("--hold-days",type=int,default=10)
    a=p.parse_args(); closes=[float(x) for x in a.closes.split(",")] if a.closes else DEMO
    print(json.dumps(backtest(closes,a.hold_days),indent=2))
