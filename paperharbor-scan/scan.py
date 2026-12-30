"""Scan supplied daily closes for simple paper setups. Invented demo data by default."""
import argparse, json, statistics
def sma(values, n): return sum(values[-n:])/n if len(values)>=n else None
def scan(symbol, closes, volumes=None):
    if len(closes)<25: raise ValueError("need at least 25 daily closes")
    if any(c<=0 for c in closes): raise ValueError("closes must be positive")
    last=closes[-1]; prior_high=max(closes[-21:-1]); prior_low=min(closes[-21:-1])
    avg20=sma(closes,20); avg50=sma(closes,50) if len(closes)>=50 else avg20
    found=[]
    vol_ok=True
    if volumes and len(volumes)>=21:
        vol_ok=volumes[-1] > 1.2*(sum(volumes[-21:-1])/20)
    if last>prior_high and vol_ok:
        found.append({"strategy":"breakout","reason":"close above the prior 20 day high","strength":round((last/prior_high-1)*100,2)})
    if avg20 and avg50 and avg20>avg50 and abs(last/avg20-1)<=0.02 and last>closes[-2]:
        found.append({"strategy":"pullback","reason":"uptrend dipped near its 20 day average and turned up","strength":round((1-abs(last/avg20-1))*10,2)})
    if avg20 and last < avg20*0.93 and avg50 and avg20>avg50*0.98:
        found.append({"strategy":"mean_reversion","reason":"price fell unusually far below its 20 day average","strength":round((avg20/last-1)*100,2)})
    if closes[-2] < prior_low and last>prior_low and last>closes[-2]*1.01:
        found.append({"strategy":"liquidity_sweep","reason":"price dipped under an old low and snapped back above it","strength":round((last/prior_low-1)*100,2)})
    high=max(closes); 
    if last < high*0.8 and len(closes)>=60 and last>sma(closes,60):
        found.append({"strategy":"long_term","reason":"well off its high and recovering above its 60 day average","strength":round((1-last/high)*100,2)})
    found.sort(key=lambda x:x["strength"], reverse=True)
    return {"symbol":symbol.upper(),"last_close":last,"setups":found,
      "status":"setup_found" if found else "no_setup_today",
      "note":"Paper only. A setup is a question for the risk desk, not an order."}
DEMO=[100+i*0.4 for i in range(24)]+[112]
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--symbol",default="DEMO"); p.add_argument("--closes",help="comma separated daily closes, oldest first")
    a=p.parse_args(); closes=[float(x) for x in a.closes.split(",")] if a.closes else DEMO
    print(json.dumps(scan(a.symbol,closes),indent=2))
