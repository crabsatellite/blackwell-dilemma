"""Audit two dated scorecards offline. Python 3.10+, standard library.
Use the two supplied JSON inputs from the cited snapshot and count archive.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
import json, math, hashlib, datetime

def load(name):
    data=Path(name).read_bytes()
    return json.loads(data),hashlib.sha256(data).hexdigest()

def rank(values):
    order=sorted(values,reverse=True)
    if len(set(order))!=len(order):
        raise ValueError("ties require a different reference distribution")
    return [order.index(v)+1 for v in values]

def statistic(a,b):
    n=len(a)
    return sum((i-j)**2 for i,j in zip(rank(a),rank(b)))

def rho(a,b):
    n=len(a)
    return round(1-6*statistic(a,b)/(n*(n*n-1)),9)

def main():
    snapshots,h1=load("snapshots.json")
    archive,h2=load("live_prediction_verification_2026-05-21.json")
    seq=[r for r in snapshots["snapshots"] if r["date"]<="2026-06-19"]
    first=datetime.date(2026,3,26)
    assert [r["date"] for r in seq]==[(first+datetime.timedelta(days=i)).isoformat() for i in range(86)]
    days={z["date"]:z["frameworks"] for z in seq}
    base=days["2026-03-26"]
    names=sorted(base,key=lambda k:base[k]["stars"],reverse=True)
    assert names[0]=="LangChain" and len(names)==10
    lt=names.index("LiteLLM")
    n=len(names)
    stars=[base[k]["stars"] for k in names]
    f0=[base[k]["forks"] for k in names]
    windows=archive["commit_count_windows"]
    out=dict(inputs=[h1,h2],days=len(days),names=names,stars=stars,forks=f0)
    for date,w in [("2026-05-21","verification"),("2026-06-19","latest")]:
        y=days[date]
        growth=[F(y[k]["forks"],base[k]["forks"]) for k in names]
        counts=[(windows["t0"][k]["count"],windows[w][k]["count"]) for k in names]
        egr=[f*F(v,u) for f,(u,v) in zip(growth,counts)]
        delta=[y[k]["forks"]-base[k]["forks"] for k in names]
        rr=rank(growth)
        stored=archive["verification" if w=="verification" else "current_extension"]["egr_rows"]
        for row in stored:
            j=names.index(row["framework"])
            assert math.isclose(row["ecosystem_growth_ratio"],float(egr[j]),rel_tol=1e-12)
        zeros=sum(y[k]["commits_4w"]==0 for k in names)
        out[date]=dict(end_forks=[y[k]["forks"] for k in names],fork_ranks=rr,composite_ranks=rank(egr),
            ratio_spearman=rho(stars,growth),change_spearman=rho(stars,delta),
            count_pairs=counts,diagnostic_zeros=zeros,leader_outranked_by=[k for j,k in enumerate(names)
                if stars[j]<60000 and egr[j]>egr[0]],leader_ratio=float(growth[0]),leader_composite=float(egr[0]))
        if w=="verification":
            omit=[]
            for j in range(n):
                keep=lambda x:x[:j]+x[j+1:]
                omit.append(rho(keep(stars),keep(growth)))
            out["omit"]=omit
            out["fork_base_rho"]=rho(stars,f0)
            out["baseline_change_rho"]=rho(f0,delta)
            D=statistic(stars,growth)
            tail=joint=total=0
            idx=tuple(range(1,n+1))
            for r in permutations(idx):
                d=sum((i-j)**2 for i,j in zip(idx,r))
                total+=1
                tail+=d>=D
                joint+=(6*d>=n*(n*n-1) and r[0]>=6 and r[lt]<r[0])
            out["permutations"]=dict(D=D,tail=tail,joint=joint,total=total)
    print(json.dumps(out,sort_keys=True,indent=2))

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    main()
