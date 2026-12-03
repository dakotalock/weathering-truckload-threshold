"""Exact dispatch threshold for a two-destination fixed-trip carbon ledger."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import ceil


def f(x):
    return F(str(x))


@dataclass(frozen=True)
class Dispatch:
    gain: F
    tonnes: F
    trips: int
    allocation: tuple


def optimize(lots, payload, fixed, receiving_cap=None):
    rows=[tuple(map(f,row)) for row in lots]
    Q,B=map(f,(payload,fixed))
    if Q<=0 or B<0 or any(s<0 for s,m in rows):
        raise ValueError("require positive payload and nonnegative supplies and trip charge")
    ranked=sorted((i for i,(s,m) in enumerate(rows) if s>0 and m>0),
                  key=lambda i:rows[i][1],reverse=True)
    S=sum((rows[i][0] for i in ranked),F(0))
    if receiving_cap is not None:
        cap=f(receiving_cap)
        if cap<0:
            raise ValueError("receiving cap must be nonnegative")
        S=min(S,cap)
    best_gain=best_tonnes=F(0)
    if not S:
        return Dispatch(F(0),F(0),0,tuple(F(0) for _ in rows))
    j=0
    remaining=rows[ranked[0]][0]
    gross=running=F(0)
    for trip in range(1,ceil(S/Q)+1):
        target=min(Q*trip,S)
        while running<target:
            take=min(remaining,target-running)
            running+=take
            gross+=take*rows[ranked[j]][1]
            remaining-=take
            if remaining==0:
                j+=1
                if j<len(ranked):
                    remaining=rows[ranked[j]][0]
        gain=gross-B*trip
        if gain>best_gain:
            best_gain,best_tonnes=gain,target
    allocation=[F(0)]*len(rows)
    left=best_tonnes
    for i in ranked:
        allocation[i]=min(left,rows[i][0])
        left-=allocation[i]
    return Dispatch(best_gain,best_tonnes,ceil(best_tonnes/Q),tuple(allocation))


if __name__=="__main__":
    loads=[(6,15),(6,15)]
    singles=sum(optimize([lot],20,120).gain for lot in loads)
    pooled=optimize(loads,20,120)
    print("Forced stand-alone incremental benefit:",6*15-120,"kg CO2e per lot")
    print("Best separate gain:",singles,"kg CO2e")
    print("Pooled gain:",pooled.gain,"kg CO2e with",pooled.tonnes,"t and",pooled.trips,"trip")
    print("Positive one-trip threshold: more than",F(120,15),"dry tonnes")
