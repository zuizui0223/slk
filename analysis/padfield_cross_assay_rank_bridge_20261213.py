"""Exploratory cross-assay rank transfer and mixture-performance test.

Padfield 2020 original data. Source fitness is the author's recorded field,
not a reconstructed pairwise contest or invasion coefficient. Population is
the biological unit. Uses existing PR 122 pinned source loaders.
"""
from collections import Counter
import itertools as it
import json
import math
import statistics as st

import padfield_sorting_bridge_20261213 as sorting
import padfield_mixing_bridge_20261213 as mixing
import padfield_matched_predictive_bridge_20261213 as bridge


def clone_rows(metadata, endpoint):
    z = [r for r in endpoint if r["sample"] not in sorting.EXCLUDE]
    by_sub = {}
    for r in z:
        by_sub.setdefault(r["substrate"], []).append(float(r["od_cor"]))
    subs = sorted(s for s,v in by_sub.items() if st.mean(v)>.05)
    assert len(subs)==18
    cells = {}
    for r in z:
        if r["substrate"] not in subs or r["evolved"]=="ancestor":
            continue
        k = (r["sample"],r["population"].upper(),r["evolved"])
        d = cells.setdefault(k,{})
        assert r["substrate"] not in d
        d[r["substrate"]] = float(r["od_cor"])
    out = []
    for r in metadata:
        if r["treatment"]!="individual_clone":
            continue
        i,p,h = r["sample_name"],r["preadapt_pop"],r["evolution"]
        d = cells.get((i,p,h))
        if d is not None:
            assert set(d)==set(subs)
        f,y = float(r["fitness"]),float(r["Density_.CFU.g."])
        assert math.isfinite(f) and math.isfinite(y) and y>=0
        out.append(dict(id=i,pop=p,regime=h,fitness=f,soil=y,
                        od=st.mean(d.values()) if d else None))
    assert len(out)==48 and len({r["id"] for r in out})==48
    assert {r["id"] for r in out if r["od"] is None}=={"24","33","45"}
    return out


def pair_score(x,y):
    return sum((a>0)-(a<0) for i,j in it.combinations(range(len(x)),2)
               for a in [(x[i]-x[j])*(y[i]-y[j])])


def ranktest(rows,key,outcome):
    groups = [[r for r in rows if r["pop"]==p] for p in sorted({r["pop"] for r in rows})]
    # Each population contributes equally, even when one source clone was excluded.
    # With 3 or 4 clones, 6*tau_a is integer. Convolve exact within-population
    # label-permutation scores rather than enumerate 24**12 combinations.
    dist = Counter({0:1})
    scores, by_pop, best = [], [], 0
    for g in groups:
        x,y=[r[key] for r in g],[r[outcome] for r in g]
        n=len(g); assert n in (3,4)
        np=n*(n-1)//2
        weight=6//np
        s=pair_score(x,y)*weight
        scores.append(s)
        bx={i for i,v in enumerate(x) if v==max(x)}
        by={i for i,v in enumerate(y) if v==max(y)}
        assert len(bx)==len(by)==1
        match=bool(bx & by); best+=match
        by_pop.append(dict(pop=g[0]["pop"],n=n,tau=s/6,best_match=match))
        h=Counter(weight*pair_score(x,p) for p in it.permutations(y))
        new=Counter()
        for a,b in dist.items():
            for c,d in h.items():
                new[a+c]+=b*d
        dist=new
    total=sum(dist.values()); obs=sum(scores)
    p=sum(v for k,v in dist.items() if abs(k)>=abs(obs))/total
    loo=[st.mean(scores[:i]+scores[i+1:])/6 for i in range(len(scores))]
    return dict(n_clones=len(rows),n_populations=len(groups),
                mean_tau=st.mean(scores)/6,p=p,permutations=total,
                best_match=best,positive=sum(s>0 for s in scores),
                negative=sum(s<0 for s in scores),zero=sum(s==0 for s in scores),
                loo_range=[min(loo),max(loo)],by_population=by_pop)


def main():
    md=mixing.source()
    clones=clone_rows(md,sorting.source())
    matched=[r for r in clones if r["od"] is not None]
    rank=dict(all_fitness_soil=ranktest(clones,"fitness","soil"),
              matched_fitness_soil=ranktest(matched,"fitness","soil"),
              matched_od_soil=ranktest(matched,"od","soil"),
              matched_od_fitness=ranktest(matched,"od","fitness"))
    rank["by_history_descriptive"]={h:ranktest([r for r in clones if r["regime"]==h],
                                               "fitness","soil")
                                    for h in ("with_community","without_community")}
    mix=mixing.matched(md)
    enriched=[]
    for r in mix:
        g=[a for a in clones if a["pop"]==r["pop"] and a["regime"]==r["regime"]]
        assert len(g)==4 and set(a["id"] for a in g)==set(r["component_ids"])
        f=[a["fitness"] for a in g]
        enriched.append(dict(**r,fit_mean=st.mean(f),fit_sd=st.stdev(f),
                             logmix=math.log(r["mix"]),logavg=math.log(r["single_mean"])))
    primary=[r for r in enriched if r["pop"] not in {"WT-3","WT-6"}]
    assert len(enriched)==11 and len(primary)==9
    res={name:{key:{outcome:bridge.association(rows,key,outcome)
                     for outcome in ("logratio","gain","logmix","logavg")}
               for key in ("fit_mean","fit_sd")}
         for name,rows in (("all",enriched),("matched9",primary),
                           ("omit_B5",[r for r in enriched if r["pop"]!="WT-B5"]))}
    a=rank["all_fitness_soil"]; b=rank["matched_od_soil"]
    assert a["best_match"]==3 and a["permutations"]==24**12
    assert math.isclose(a["mean_tau"],-1/12,abs_tol=1e-12)
    assert math.isclose(a["p"],.6254668091792412,abs_tol=1e-12)
    assert math.isclose(b["p"],.17533860919371042,abs_tol=1e-12)
    r=res["all"]["fit_sd"]["logratio"]
    assert math.isclose(r["r"],.3055483133551114,abs_tol=1e-10)
    assert math.isclose(r["p"],.4471875,abs_tol=1e-12)
    assert math.isclose(r["history_plus_predictor_rmse"],1.5314941153182369,abs_tol=1e-10)
    # Synthetic rank direction controls.
    assert pair_score([1,2,3],[1,2,3])==3
    assert pair_score([1,2,3],[3,2,1])==-3
    print(json.dumps(dict(clones=clones,rank_transfer=rank,
        mixture_predictors=res,mixture_populations=enriched,
        scope="exploratory single programme; source fitness column; no causal competitive or NFDS inference"),
        indent=2,allow_nan=False))


if __name__=="__main__":
    main()
