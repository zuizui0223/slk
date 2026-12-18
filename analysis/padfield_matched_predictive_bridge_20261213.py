"""Matched-population test of sorting envelope vs realised mixture density.

Post-source exploratory, one original programme. Run with no arguments.
Uses the pinned source loaders and definitions already in PR 122.
"""
import itertools as it
import json
import math
import statistics as st

import padfield_sorting_bridge_20261213 as sorting
import padfield_mixing_bridge_20261213 as mixing


def join(z, mix, subs):
    # z is the author endpoint, including 33/45 for explicit sensitivity.
    cells = {}
    for r in z:
        if r["substrate"] not in subs or r["evolved"] == "ancestor":
            continue
        k = (r["evolved"], r["population"].upper(), r["sample"], r["substrate"])
        assert k not in cells
        cells[k] = float(r["od_cor"])
    out = []
    for r in mix:
        ids = r["component_ids"]
        assert len(ids) == len(set(ids)) == 4
        X = [[cells[(r["regime"], r["pop"], i, s)] for s in subs] for i in ids]
        m = sorting.metrics(X)
        out.append({**r, **{k: m[k] for k in ("gap", "relative_gap", "disp", "avg")},
                    "excluded_component": bool(set(ids) & sorting.EXCLUDE)})
    assert len(out) == 11
    return out


def center(rows, key):
    means = {g: st.mean(r[key] for r in rows if r["regime"] == g)
             for g in {r["regime"] for r in rows}}
    return [r[key] - means[r["regime"]] for r in rows]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def correlation(x, y):
    return dot(x, y)/math.sqrt(dot(x,x)*dot(y,y))


def association(rows, key, outcome):
    x, y = center(rows, key), center(rows, outcome)
    obs = correlation(x, y)
    denom = math.sqrt(dot(x,x)*dot(y,y))
    groups = [[i for i,r in enumerate(rows) if r["regime"] == g]
              for g in ("with_community", "without_community")]
    # Within-history permutation: the denominator is invariant.
    scores = [[sum(x[i]*y[j] for i,j in zip(g, p))
               for p in it.permutations(g)] for g in groups]
    n = len(scores[0])*len(scores[1])
    hits = sum(abs((a+b)/denom) >= abs(obs)-1e-12
               for a in scores[0] for b in scores[1])
    loo, err0, err1 = [], [], []
    for i,r in enumerate(rows):
        train = rows[:i]+rows[i+1:]
        xx, yy = center(train,key), center(train,outcome)
        loo.append(correlation(xx,yy))
        same = [a for a in train if a["regime"] == r["regime"]]
        mx = st.mean(a[key] for a in same)
        my = st.mean(a[outcome] for a in same)
        beta = dot(xx,yy)/dot(xx,xx)
        err0.append((r[outcome]-my)**2)
        err1.append((r[outcome]-my-beta*(r[key]-mx))**2)
    return dict(r=obs,p=hits/n,allocations=n,loo_range=[min(loo),max(loo)],
                history_rmse=math.sqrt(st.mean(err0)),
                history_plus_predictor_rmse=math.sqrt(st.mean(err1)))


def main():
    z = sorting.source()
    mix = mixing.matched(mixing.source())
    d = {}
    for r in z:
        if r["sample"] not in sorting.EXCLUDE:
            d.setdefault(r["substrate"],[]).append(float(r["od_cor"]))
    subs = sorted(k for k,v in d.items() if st.mean(v)>.05)
    assert len(subs) == 18
    joined = join(z,mix,subs)
    primary = [r for r in joined if not r["excluded_component"]]
    assert len(primary)==9
    assert {r["pop"] for r in joined if r["excluded_component"]} == {"WT-3","WT-6"}
    res = {name: {outcome: {key: association(rows,key,outcome)
                           for key in ("relative_gap","gap","disp","avg")}
                  for outcome in ("logratio","gain")}
           for name,rows in (("primary",primary),("including_excluded",joined))}
    p = res["primary"]["logratio"]["relative_gap"]
    a = res["including_excluded"]["logratio"]["relative_gap"]
    assert p["allocations"] == 2880 and a["allocations"] == 86400
    assert math.isclose(p["r"],-.23988842944166208,abs_tol=1e-10)
    assert math.isclose(p["p"],1574/2880,abs_tol=1e-12)
    assert math.isclose(a["r"],-.21254186492938054,abs_tol=1e-10)
    assert math.isclose(p["history_plus_predictor_rmse"],1.6777773561287486,abs_tol=1e-10)
    print(json.dumps(dict(populations=joined,results=res,
        scope="matched original population association; post-source; no causal payoffs or equivalence"),
        indent=2,allow_nan=False))


if __name__ == "__main__":
    main()
