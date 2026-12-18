"""Exploratory matched four-clone mixing audit from Padfield et al. (2020).

No independence of component clones is assumed for the contrasts: one
pre-adaptation population is one unit. One microcosm per clone/mix; selected
maximum has upward noise bias. Final CFU density is NOT lineage fitness.
Run: python analysis/padfield_mixing_bridge_20261213.py [local_metadata_csv]
"""
import csv
import hashlib
import io
import itertools
import json
import math
import statistics as st
import sys
import urllib.request
from pathlib import Path

COMMIT = "d66645c02e0b1b12ae9e8b7543a0070fe47a9d2f"
BLOB = "e6c845ddbbb06ca09161705e14d8ff10e8f9a06d"
URL = ("https://raw.githubusercontent.com/padpadpadpad/"
       "Padfield_2020_ISME_preadaptation_diversity_effect/"
       + COMMIT + "/data/metadata.csv")

def source():
    if len(sys.argv)>1:
        raw=Path(sys.argv[1]).read_bytes()
    else:
        with urllib.request.urlopen(URL,timeout=60) as f:
            raw=f.read()
    assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==BLOB
    rows=list(csv.DictReader(io.StringIO(raw.decode())))
    assert len(rows)==102
    return rows

def matched(rows):
    singles=[r for r in rows if r["treatment"]=="individual_clone"]
    mixtures=[r for r in rows if r["treatment"]=="4_related_clones"]
    assert len(singles)==48 and len(mixtures)==11
    out=[]
    for mix in sorted(mixtures,key=lambda r:r["preadapt_pop"]):
        pop=mix["preadapt_pop"]
        regime=mix["evolution"]
        s=[r for r in singles if r["preadapt_pop"]==pop and r["evolution"]==regime]
        assert len(s)==4 and len({r["sample_name"] for r in s})==4
        v=[float(r["Density_.CFU.g."]) for r in s]
        m=float(mix["Density_.CFU.g."])
        assert all(math.isfinite(x) and x>=0 for x in v) and m>0 and st.mean(v)>0
        avg=st.mean(v)
        out.append(dict(pop=pop,regime=regime,mix=m,single_mean=avg,
                        single_max=max(v),ratio=m/avg,logratio=math.log(m/avg),
                        max_ratio=m/max(v),gain=m-avg,
                        component_ids=sorted(r["sample_name"] for r in s),
                        component_values={r["sample_name"]:float(r["Density_.CFU.g."]) for r in s}))
    assert len({r["pop"] for r in out})==11
    return out

def summary(rows):
    return dict(n=len(rows),mix_mean=st.mean(r["mix"] for r in rows),
                single_mean=st.mean(r["single_mean"] for r in rows),
                mean_ratio=st.mean(r["ratio"] for r in rows),
                geometric_ratio=math.exp(st.mean(r["logratio"] for r in rows)),
                exceed_mean=sum(r["ratio"]>1 for r in rows),
                exceed_max=sum(r["max_ratio"]>1 for r in rows))

def contrast(rows,key):
    a=[r[key] for r in rows if r["regime"]=="with_community"]
    b=[r[key] for r in rows if r["regime"]=="without_community"]
    v=a+b
    d=st.mean(a)-st.mean(b)
    hits=0
    n=0
    for ids in itertools.combinations(range(len(v)),len(a)):
        t=set(ids)
        delta=st.mean(v[i] for i in t)-st.mean(v[i] for i in range(len(v)) if i not in t)
        hits+=abs(delta)>=abs(d)-1e-8
        n+=1
    loo=[st.mean(a[:i]+a[i+1:])-st.mean(b) for i in range(len(a))]
    loo += [st.mean(a)-st.mean(b[:i]+b[i+1:]) for i in range(len(b))]
    return dict(co=st.mean(a),mono=st.mean(b),diff=d,p=hits/n,allocations=n,
                loo_range=[min(loo),max(loo)])

def main():
    rows=matched(source())
    groups={k:summary([r for r in rows if r["regime"]==k])
            for k in ("with_community","without_community")}
    keys=("ratio","logratio","mix","single_mean","gain")
    tests={k:contrast(rows,k) for k in keys}
    sensitivity={label:{k:contrast([r for r in rows if r["pop"]!=pop],k) for k in keys}
                 for label,pop in (("omit_lowest_mix_ratio","WT-B5"),("omit_zero_single_record_group","WT-6"))}
    assert summary(rows)["exceed_mean"]==5 and summary(rows)["exceed_max"]==0
    assert math.isclose(groups["with_community"]["mean_ratio"],.4609932583846369)
    assert math.isclose(groups["without_community"]["mean_ratio"],1.1353806653862015)
    assert math.isclose(tests["ratio"]["p"],11/462)
    assert math.isclose(tests["gain"]["diff"],-2021180)
    print(json.dumps(dict(source=dict(url=URL,blob=BLOB),populations=rows,
        overall=summary(rows),by_history=groups,tests=tests,sensitivity=sensitivity,
        missing_mixture="WT-B6",scope="exploratory population-matched final CFU/g, not a causal architecture or invasion assay"),
        indent=2,allow_nan=False))

if __name__=="__main__":
    main()
