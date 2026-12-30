"""The five plain buying rules on the shelf, in original wording."""
import argparse, json
STRATEGIES={
 "breakout":{"buys_when":"price closes above its prior 20 day high on stronger than usual volume","idea":"follow a trend that just proved itself","watch_out":"false breakouts fail fast, so the stop matters"},
 "pullback":{"buys_when":"an uptrend dips to near its 20 day average and turns back up","idea":"join a trend at a calmer price","watch_out":"a dip can become a downtrend"},
 "mean_reversion":{"buys_when":"an uptrend drops unusually far below its average","idea":"stretched prices often snap partway back","watch_out":"sometimes the drop is real news, not stretch"},
 "liquidity_sweep":{"buys_when":"price dips under an old low, then closes back above it with force","idea":"the dip flushed out sellers and buyers stepped in","watch_out":"needs the snap back, never buy the dip alone"},
 "long_term":{"buys_when":"a market well off its high is recovering and held for months, up to a year","idea":"patience while a beaten down market heals","watch_out":"recovery can take far longer than planned"},
}
def shelf(name=None):
    if name:
        if name not in STRATEGIES: raise ValueError("unknown strategy: "+name)
        return {"strategy":name, **STRATEGIES[name], "paper_only":True}
    return {"strategies":STRATEGIES,"paper_only":True,"note":"Rules based on public ideas. Nobody endorsed them."}
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("name",nargs="?"); a=p.parse_args()
    print(json.dumps(shelf(a.name),indent=2))
