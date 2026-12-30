"""Position sizing with hard desk limits. Paper account only."""
import argparse, json
LIMITS={"account":10000.0,"risk_pct":1.0,"max_open":5}
def size_trade(entry, stop, target=None, account=10000.0, risk_pct=1.0, open_positions=0, max_open=5):
    if entry<=0 or stop<=0 or account<=0: raise ValueError("entry, stop and account must be positive")
    if stop>=entry: raise ValueError("buying only: stop must sit below entry")
    if risk_pct>1.0: raise PermissionError("desk limit: risk at most 1 percent of the paper account per trade")
    if open_positions>=max_open: raise PermissionError("desk limit: at most 5 paper trades open at once")
    risk_money=account*risk_pct/100; per_share=entry-stop
    shares=int(risk_money//per_share)
    if shares<1: raise ValueError("risk budget buys less than one share at this stop distance")
    result={"shares":shares,"entry":entry,"stop":stop,"risk_money":round(shares*per_share,2),
      "position_value":round(shares*entry,2),"account":account,"risk_pct":risk_pct,
      "status":"waiting_for_human_approval","paper_only":True}
    if target:
        if target<=entry: raise ValueError("target must sit above entry for a buy")
        result["target"]=target; result["reward_to_risk"]=round((target-entry)/per_share,2)
    return result
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--entry",type=float,default=100); p.add_argument("--stop",type=float,default=95); p.add_argument("--target",type=float,default=110)
    a=p.parse_args(); print(json.dumps(size_trade(a.entry,a.stop,a.target),indent=2))
