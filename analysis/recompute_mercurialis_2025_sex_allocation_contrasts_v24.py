#!/usr/bin/env python3
"""Recompute V24 from nine verified V23 group means, without network access.

This is not a raw-data fit, inference on wild inbreeding depression, or a
replication across independently evolved sexual systems.
"""
import json
import math
import sys
from pathlib import Path
from statistics import mean

EXPECTED_DIGEST = "md5:ea198a76d60cdf412638c77e6e0e3d80"

def compute(receipt):
    src = receipt["source"]
    if (src["archive_verified_digest"] != EXPECTED_DIGEST
        or src["source_state"] != "verified_descriptive"
        or src["verified_normalized_population_mother_overlap"] != 181):
        raise ValueError("V23 source provenance mismatch")
    rows = receipt["source_v23_strata"]
    expected = {f"P{p}_sex_allocation_tertile_{k}" for p in range(1,4) for k in range(1,4)}
    if set(rows) != expected:
        raise ValueError("Exactly nine source cells required")
    pops = {}
    for p in range(1,4):
        cs = [rows[f"P{p}_sex_allocation_tertile_{k}"] for k in range(1,4)]
        ns = [c["n_complete"] for c in cs]
        w0 = [c["mean_total_fitness_scenario_0"] for c in cs]
        w1 = [c["mean_total_fitness_scenario_1"] for c in cs]
        if any(n <= 0 for n in ns) or any(not math.isfinite(v) for v in w0+w1):
            raise ValueError("Empty or nonfinite cell")
        if any(a <= 0 or b < 0 or b > a for a,b in zip(w0,w1)):
            raise ValueError("Unexpected scenario means")
        for c,a,b in zip(cs,w0,w1):
            if abs((b-a)-c["mean_paired_delta_1_minus_0"]) > 1e-6:
                raise ValueError("Paired means inconsistent")
        losses = [100*(1-b/a) for a,b in zip(w0,w1)]
        contrast = lambda w: (w[0]+w[2])/2-w[1]
        rank = lambda w: sorted(range(1,4),key=lambda k:-w[k-1])
        pops[f"P{p}"] = dict(
            n_complete=ns,
            relative_loss_percent=losses,
            mean_absolute_loss=[a-b for a,b in zip(w0,w1)],
            middle_minus_mean_tail_relative_loss_pp=losses[1]-(losses[0]+losses[2])/2,
            middle_minus_larger_tail_relative_loss_pp=losses[1]-max(losses[0],losses[2]),
            tail_mean_minus_middle_at_ID0=contrast(w0),
            tail_mean_minus_middle_at_ID1=contrast(w1),
            increase_tail_advantage=contrast(w1)-contrast(w0),
            rank_ID0=rank(w0),rank_ID1=rank(w1))
    ps = list(pops.values())
    total = sum(sum(p["n_complete"]) for p in ps)
    if total != 180:
        raise ValueError("Expected 180 complete paired records")
    key = "middle_minus_mean_tail_relative_loss_pp"
    return dict(
        populations=pops, complete_pairs=total,
        middle_relative_loss_exceeds_both_tails_populations=sum(p["middle_minus_larger_tail_relative_loss_pp"]>0 for p in ps),
        mean_middle_minus_mean_tail_relative_loss_pp=mean(p[key] for p in ps),
        mean_increase_tail_advantage=mean(p["increase_tail_advantage"] for p in ps),
        leave_one_population_out_mean_middle_minus_mean_tail_relative_loss_pp=[
            mean(p[key] for j,p in enumerate(ps) if j!=i) for i in range(3)],
        rank_order_changed_populations=sum(p["rank_ID0"]!=p["rank_ID1"] for p in ps))

def verify(actual, expected):
    if isinstance(expected, dict):
        assert set(actual)==set(expected)
        for k in expected:
            verify(actual[k],expected[k])
    elif isinstance(expected,list):
        assert len(actual)==len(expected)
        for a,b in zip(actual,expected):
            verify(a,b)
    elif isinstance(expected,(int,float)):
        assert math.isclose(actual,expected,rel_tol=0,abs_tol=1e-6),(actual,expected)
    else:
        assert actual==expected

if __name__=="__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"results/mercurialis_2025_sex_allocation_contrasts_v24.json"
    receipt=json.loads(path.read_text())
    result=compute(receipt)
    verify(result,receipt["results"])
    print(json.dumps(result,indent=2))
    print("SLK_V24_FROZEN_CONTRASTS_REPRODUCED")
