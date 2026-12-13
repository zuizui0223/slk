"""Exploratory Padfield resource-sorting bridge (2026-12-13).

Uses the BITA V11 endpoint, author exclusions and substrate rule. A sorting
envelope is NOT measured mixed-culture performance, fitness, or SLK R.
Run: python analysis/padfield_sorting_bridge_20261213.py [local_original_csv]
Without a path, downloads the pinned public author source.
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
BLOB = "aa339a5c7fd2e4fccf721d800ec3d487ee7fa1c9"
SHA256 = "646b6a0cdc3669d1a2794f0fb4c7e7bf20ff0740d0b830d7e524b484b4cf50e5"
URL = ("https://raw.githubusercontent.com/padpadpadpad/"
       "Padfield_2020_ISME_preadaptation_diversity_effect/"
       + COMMIT + "/data/resource_use_data.csv")
EXCLUDE = {"33", "45"}

def source():
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1]).read_bytes()
    else:
        with urllib.request.urlopen(URL, timeout=60) as f:
            raw = f.read(1864407)
    assert len(raw) == 1864406
    assert hashlib.sha256(raw).hexdigest() == SHA256
    assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == BLOB
    data = list(csv.DictReader(io.StringIO(raw.decode())))
    assert len(data) == 14912
    z = [r for r in data if r["od_wave"] == "590" and r["tp"] == "T4"]
    assert len(z) == 1664
    return z

def metrics(X):
    g = max(map(st.mean, X))
    o = st.mean(map(max, zip(*X)))
    m = st.mean(map(st.mean, X))
    assert g > 0 and o + 1e-12 >= g >= m - 1e-12
    vp = st.mean(math.dist(a,b) for a,b in itertools.combinations(X,2))
    return dict(best=g, oracle=o, avg=m, gap=o-g, relative_gap=(o-g)/g,
                disp=vp, uniform_cost=g-m, relative_uniform_cost=(g-m)/g)

def populations(rows, subs):
    grouped = {}
    for r in rows:
        if r["substrate"] not in subs:
            continue
        key = (r["evolved"],r["population"])
        d = grouped.setdefault(key,{}).setdefault(r["sample"],{})
        v = float(r["od_cor"])
        assert math.isfinite(v) and r["substrate"] not in d
        d[r["substrate"]] = v
    out = []
    for (regime,pop),d in sorted(grouped.items()):
        assert len(d) >= 3 and all(set(v) == set(subs) for v in d.values())
        X = [tuple(v[s] for s in subs) for v in d.values()]
        full = metrics(X)
        rare = [metrics(c) for c in itertools.combinations(X,3)]
        out.append(dict(regime=regime,population=pop,n=len(X),
                        sample_ids=sorted(d),all=full,
                        rare={k:st.mean(v[k] for v in rare) for k in full}))
    return out

def compare(rows, mode, key):
    a = [r[mode][key] for r in rows if r["regime"]=="with_community"]
    b = [r[mode][key] for r in rows if r["regime"]=="without_community"]
    assert len(a)==len(b)==6
    v = a+b
    d = st.mean(a)-st.mean(b)
    hits = 0
    n = 0
    for ids in itertools.combinations(range(12),6):
        t = set(ids)
        delta = st.mean(v[i] for i in t)-st.mean(v[i] for i in range(12) if i not in t)
        hits += abs(delta)>=abs(d)-1e-12
        n += 1
    assert n==924
    loo = [st.mean(a[:i]+a[i+1:])-st.mean(b) for i in range(6)]
    loo += [st.mean(a)-st.mean(b[:i]+b[i+1:]) for i in range(6)]
    return dict(co=st.mean(a),mono=st.mean(b),diff=d,p=hits/n,
                loo_range=[min(loo),max(loo)],allocations=n)

def main():
    # Negative control: identical rank across substrates cannot benefit from sorting.
    assert metrics([[1,2],[2,3],[3,4]])["gap"] == 0
    assert math.isclose(metrics([[2,0],[0,2],[1,1]])["gap"],1)
    z = source()
    primary = [r for r in z if r["sample"] not in EXCLUDE]
    by_sub = {}
    for r in primary:
        by_sub.setdefault(r["substrate"],[]).append(float(r["od_cor"]))
    subs = sorted(s for s,vs in by_sub.items() if st.mean(vs)>.05)
    assert len(subs)==18
    rows = populations(primary,subs)
    incl = populations(z,subs)
    assert sum(r["n"] for r in rows if r["regime"]!="ancestor")==45
    result = {mode:{k:compare(rows,mode,k) for k in rows[0]["all"]}
              for mode in ("all","rare")}
    sensitivity = {k:compare(incl,"rare",k) for k in rows[0]["all"]}
    # Cross-check published BITA V11 and the independently executed JS reanalysis.
    assert math.isclose(result["all"]["disp"]["co"],.4048130557842988,abs_tol=1e-9)
    assert math.isclose(result["all"]["disp"]["mono"],.4798378290340426,abs_tol=1e-9)
    assert math.isclose(result["rare"]["gap"]["co"],.023664351851851863,abs_tol=1e-9)
    assert math.isclose(result["rare"]["gap"]["mono"],.03494675925925933,abs_tol=1e-9)
    assert math.isclose(result["rare"]["relative_gap"]["p"],544/924,abs_tol=1e-12)
    print(json.dumps(dict(source=dict(url=URL,blob=BLOB,sha256=SHA256),
        substrates=subs,populations=rows,results=result,including_excluded_rare=sensitivity,
        scope="post-source, descriptive OD sorting envelope, not causal specialization or fitness"),
        indent=2,allow_nan=False))

if __name__=="__main__":
    main()
