"""Independent van Houte 2021 experiment: sorting opportunity vs fitness transfer.

Exploratory, post-source analysis. Population, not clone or substrate, is the
evolutionary replicate. No mixture intervention or causal recovery R measured.
The archived release v1.0 is verified by the original Git blob IDs.
"""
import csv
import hashlib
import io
import itertools as it
import json
import math
import statistics as st
import urllib.request

import padfield_sorting_bridge_20261213 as sorting

BASE="https://raw.githubusercontent.com/padpadpadpad/vanHoute_et_al_2020_JEB/v1.0/data/"
SOURCES={
    "biolog_plate_data.csv":"1762e616ddfecc8d08049da76a5faaf084207282",
    "relative_fitness_analysis.csv":"0f947b9c96868a9b193368873ac9bb6228cf1862",
    "abundance_analysis.csv":"084849080d1013b38480ace84fa60c423af10e8a",
}

def load(name):
    with urllib.request.urlopen(BASE+name,timeout=60) as f:
        raw=f.read()
    assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==SOURCES[name]
    rows=list(csv.reader(io.StringIO(raw.decode("utf-8-sig"))))
    return [[x.strip() for x in r] for r in rows[1:] if any(x.strip() for x in r)]

def parse_profiles(rows):
    assert len(rows)==120
    groups={}
    t=rep=""
    for r in rows:
        assert len(r)==99
        if r[0]: t=r[0].upper()
        if r[1]: rep=r[1]
        assert t in ("STATIC","MIXED") and rep in tuple(map(str,range(1,7)))
        x=[float(v) for v in r[3:]]
        assert all(math.isfinite(v) for v in x)
        d=groups.setdefault(t[0]+rep,{})
        assert r[2] not in d
        d[r[2]]=x
    assert len(groups)==12 and all(set(d)==set(map(str,range(1,11))) for d in groups.values())
    keep=[j for j in range(96) if j+1 not in (21,37,63,76)
          and all(x[j]>=.1 for d in groups.values() for x in d.values())]
    assert len(keep)==92
    return groups,keep

def relfit(r):
    p,q=float(r[4]),float(r[7])
    assert 0<p<1 and 0<q<1
    assert abs(p-int(r[2])/(int(r[2])+int(r[3])))<1e-8
    assert abs(q-int(r[5])/(int(r[5])+int(r[6])))<1e-8
    return q*(1-p)/(p*(1-q))

def metrics(X):
    m=sorting.metrics(X)
    return dict(M=m["avg"],G=m["best"],O=m["oracle"],Q=m["gap"],
                QR=m["relative_gap"],VP=m["disp"],
                VG=st.mean(st.variance(col) for col in zip(*X)))

def matched():
    groups,keep=parse_profiles(load("biolog_plate_data.csv"))
    fit=load("relative_fitness_analysis.csv")
    ab=load("abundance_analysis.csv")
    assert len(fit)==24 and len(ab)==12
    out=[]
    for id,d in sorted(groups.items()):
        f=[r for r in fit if r[0]==id]
        assert len(f)==2 and {r[1] for r in f}=={"STATIC","MIXED"}
        fs=relfit(next(r for r in f if r[1]=="STATIC"))
        fm=relfit(next(r for r in f if r[1]=="MIXED"))
        ar=[r for r in ab if r[0][0].upper()+r[1]==id]
        assert len(ar)==1
        cfu=float(ar[0][6]); assert cfu>0
        m=metrics([[x[j] for j in keep] for x in d.values()])
        m96=metrics(list(d.values()))
        total=cfu*(25 if id[0]=="S" else 3)
        out.append(dict(id=id,h=id[0],**m,qr96=m96["QR"],fs=fs,fm=fm,
                        logfs=math.log(fs),logfm=math.log(fm),delta=math.log(fs/fm),
                        d_abs=fs-fm,logavg=math.log(fs*fm)/2,worst=min(fs,fm),
                        cfu=cfu,total=total,logcfu=math.log(cfu),logtotal=math.log(total)))
    return out,[j+1 for j in keep]

def contrast(rows,key):
    s=[r[key] for r in rows if r["h"]=="S"]
    m=[r[key] for r in rows if r["h"]=="M"]
    assert len(s)==len(m)==6
    x=s+m; d=st.mean(s)-st.mean(m)
    hits=0; n=0
    for ids in it.combinations(range(12),6):
        a=set(ids)
        z=st.mean(x[i] for i in a)-st.mean(x[i] for i in range(12) if i not in a)
        hits+=abs(z)>=abs(d)-1e-12; n+=1
    loo=[st.mean(s[:i]+s[i+1:])-st.mean(m) for i in range(6)]
    loo += [st.mean(s)-st.mean(m[:i]+m[i+1:]) for i in range(6)]
    return dict(S=st.mean(s),M=st.mean(m),diff=d,p=hits/n,allocations=n,
                loo=[min(loo),max(loo)])

def center(rows,k):
    means={h:st.mean(r[k] for r in rows if r["h"]==h) for h in ("S","M")}
    return [r[k]-means[r["h"]] for r in rows]

def dot(a,b): return sum(x*y for x,y in zip(a,b))

def corr(x,y): return dot(x,y)/math.sqrt(dot(x,x)*dot(y,y))

def association(rows,k,ykey):
    x,y=center(rows,k),center(rows,ykey)
    den=math.sqrt(dot(x,x)*dot(y,y)); r=dot(x,y)/den
    groups=[[i for i,a in enumerate(rows) if a["h"]==h] for h in ("S","M")]
    scores=[[sum(x[i]*y[j] for i,j in zip(g,p)) for p in it.permutations(g)] for g in groups]
    n=len(scores[0])*len(scores[1])
    hits=sum(abs((a+b)/den)>=abs(r)-1e-12 for a in scores[0] for b in scores[1])
    e0,e1,loo=[],[],[]
    for i,v in enumerate(rows):
        train=rows[:i]+rows[i+1:]
        same=[a for a in train if a["h"]==v["h"]]
        mx=st.mean(a[k] for a in same); my=st.mean(a[ykey] for a in same)
        xx,yy=center(train,k),center(train,ykey)
        b=dot(xx,yy)/dot(xx,xx)
        loo.append(corr(xx,yy))
        e0.append((v[ykey]-my)**2)
        e1.append((v[ykey]-my-b*(v[k]-mx))**2)
    return dict(r=r,p=hits/n,allocations=n,rmse0=math.sqrt(st.mean(e0)),
                rmse1=math.sqrt(st.mean(e1)),loo=[min(loo),max(loo)])

def main():
    rows,keep=matched()
    keys=("VP","VG","M","G","O","Q","QR","qr96","fs","fm","delta","d_abs","logavg","worst",
          "cfu","total","logcfu","logtotal")
    c={k:contrast(rows,k) for k in keys}
    a={k:{y:association(rows,k,y) for y in ("delta","logavg","logcfu","logfs","logfm")}
       for k in ("QR","VP","M")}
    # Numeric source anchors from independently executed original-row computation.
    assert math.isclose(c["fs"]["S"],1.9035825507163473,abs_tol=1e-10)
    assert math.isclose(c["fm"]["M"],1.3555400491552125,abs_tol=1e-10)
    assert math.isclose(c["delta"]["diff"],.47692147026086423,abs_tol=1e-10)
    assert math.isclose(c["delta"]["p"],10/924,abs_tol=1e-12)
    assert math.isclose(c["QR"]["S"],.11030426412135637,abs_tol=1e-10)
    assert math.isclose(c["QR"]["M"],.13157962413571497,abs_tol=1e-10)
    assert math.isclose(c["QR"]["p"],116/924,abs_tol=1e-12)
    assert math.isclose(a["QR"]["delta"]["r"],-.011855783892125172,abs_tol=1e-10)
    assert math.isclose(a["QR"]["delta"]["p"],.9734548611111111,abs_tol=1e-12)
    assert math.isclose(a["QR"]["delta"]["rmse1"],.3433471628009766,abs_tol=1e-10)
    print(json.dumps(dict(source=dict(base=BASE,blobs=SOURCES),substrates=keep,
        populations=rows,contrasts=c,associations=a,
        scope="independent experiment, exploratory, OD sorting envelope not realized mixture gain or architecture payoff"),
        indent=2,allow_nan=False))

if __name__=="__main__":
    main()
