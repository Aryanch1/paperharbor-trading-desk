"""Sealed paper orders. A person types the symbol, or nothing happens."""
import argparse, hashlib, json
def seal(order):
    body=json.dumps(order,sort_keys=True,separators=(",",":"))
    return hashlib.sha256(body.encode()).hexdigest()
def make_order(symbol, shares, entry, stop, target):
    if shares<1 or entry<=0 or stop>=entry or target<=entry:
        raise ValueError("need shares>=1 and stop < entry < target for a paper buy")
    order={"symbol":symbol.upper(),"shares":int(shares),"entry":entry,"stop":stop,"target":target,"paper_only":True}
    return {"order":order,"seal":seal(order),"status":"waiting_for_human_approval"}
def approve(packet, typed_symbol):
    if seal(packet["order"]) != packet["seal"]:
        raise PermissionError("seal broken: a number changed after sealing, order refused")
    if typed_symbol.strip().upper() != packet["order"]["symbol"]:
        raise PermissionError("typed symbol does not match, nothing approved")
    return {"order":packet["order"],"seal":packet["seal"],"status":"approved_for_paper_ledger",
      "note":"Recorded on paper only. No broker, no real money."}
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--symbol",default="DEMO"); p.add_argument("--type-symbol",default="")
    a=p.parse_args(); packet=make_order(a.symbol,20,100,95,110)
    print(json.dumps(approve(packet,a.type_symbol) if a.type_symbol else packet,indent=2))
