#!/usr/bin/env python3
"""Offline model: account reserves. Fees.h:49-52 accountReserve =
reserve + ownerCount*increment. Example values base 10 XRP,
increment 2 XRP are model inputs (documented-only as network values).
Amendment gate Handler.h:82."""
import json, sys
XRP=1_000_000
def reserve(base,inc,owners): return base+owners*inc
def run():
    cases=[]
    def rec(n,e,a): cases.append({"case":n,"expected":e,"actual":a,"pass":e==a})
    rec("account_reserve_formula",{"0":10*XRP,"1":12*XRP,"5":20*XRP},
        {str(n):reserve(10*XRP,2*XRP,n) for n in (0,1,5)})
    def can_spend(balance,base,inc,owners,amt):
        return "insufficient-reserve" if balance-amt<reserve(base,inc,owners) else "ok"
    rec("insufficient_reserve",["insufficient-reserve","ok"],
        [can_spend(15*XRP,10*XRP,2*XRP,1,4*XRP),can_spend(15*XRP,10*XRP,2*XRP,1,3*XRP)])
    rec("owner_count_inflation",{"owners10_reserve_xrp":30,"locked_extra_xrp":20},
        {"owners10_reserve_xrp":reserve(10,2,10),"locked_extra_xrp":reserve(10,2,10)-reserve(10,2,0)})
    rec("reserve_spike_locking",{"before":20,"after_spike":60,"spendable_25":0},
        {"before":reserve(10,2,5),"after_spike":reserve(50,2,5),
         "spendable_25":max(0,25-reserve(50,2,5))})
    objs={"trustline-A"}
    rec("duplicate_object_creation",["duplicate-rejected","created"],
        ["duplicate-rejected" if "trustline-A" in objs else "created",
         "duplicate-rejected" if "trustline-B" in objs else "created"])
    def lls(c,l): return "expired" if c>l else "valid"
    rec("expired_last_ledger_sequence",["valid","expired"],[lls(100,100),lls(101,100)])
    def rpc(b,c): return "rpcAMENDMENT_BLOCKED" if b and c else "ok"
    rec("amendment_blocked",["rpcAMENDMENT_BLOCKED","ok"],[rpc(True,True),rpc(True,False)])
    return {"cases":cases,"overall_pass":all(c["pass"] for c in cases)}
def main():
    s=run(); print(json.dumps(s,indent=2,sort_keys=True))
    if not s["overall_pass"]:
        print("HARNESS ABORT",file=sys.stderr); return 1
    print("HARNESS PASS: all cases passed",file=sys.stderr); return 0
if __name__=="__main__": sys.exit(main())
