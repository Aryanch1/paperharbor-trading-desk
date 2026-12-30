"""Monte Carlo spread of outcomes from stated assumptions. Not a forecast."""
import argparse, json, random, statistics
def simulate(win_rate=0.45, avg_win_pct=10.0, avg_loss_pct=5.0, risk_pct=1.0, trades=50, runs=10000, seed=7):
    if not 0<=win_rate<=1: raise ValueError("win_rate must be between 0 and 1")
    if avg_win_pct<=0 or avg_loss_pct<=0 or risk_pct<=0 or trades<1 or runs<100:
        raise ValueError("payoffs, risk, trades and runs must be positive")
    rng=random.Random(seed); finals=[]; ruined=0
    for _ in range(runs):
        equity=100.0
        for _ in range(trades):
            if rng.random()<win_rate: equity*=1+(risk_pct*avg_win_pct/avg_loss_pct)/100
            else: equity*=1-risk_pct/100
            if equity<=50: ruined+=1; break
        finals.append(equity)
    finals.sort()
    def pct(q): return round(finals[min(runs-1,int(q*runs))]-100,2)
    return {"runs":runs,"trades_per_run":trades,"median_return_pct":pct(0.5),
      "bad_tenth_return_pct":pct(0.1),"good_tenth_return_pct":pct(0.9),
      "share_losing_money":round(sum(1 for f in finals if f<100)/runs,4),
      "runs_cut_in_half":ruined,
      "assumptions":{"win_rate":win_rate,"avg_win_pct":avg_win_pct,"avg_loss_pct":avg_loss_pct,"risk_pct":risk_pct,"seed":seed},
      "warning":"Arithmetic on assumptions you stated, not a prediction."}
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--win-rate",type=float,default=0.45); p.add_argument("--runs",type=int,default=10000)
    a=p.parse_args(); print(json.dumps(simulate(win_rate=a.win_rate,runs=a.runs),indent=2))
