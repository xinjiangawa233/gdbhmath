from fractions import Fraction as F
from math import gcd
import random
rng=random.Random(223)
checks=0
for H in [12,30,42,72,128,250,1458]:
    G=[n for n in range(1,H) if gcd(n,H)==1]
    inv={n:pow(n,-1,H) for n in G}
    power6={pow(n,6,H) for n in G}
    fibers={x:0 for x in power6}
    for n in G: fibers[pow(n,6,H)]+=1
    assert len(set(fibers.values()))==1; checks+=1
    assert len(G)==len(power6)*fibers[1]; checks+=1
    for _ in range(4):
        a={n:rng.randint(-2,2) for n in G}
        b={n:rng.randint(-2,2) for n in G}
        q={u:sum(a[m]*b[(-u*m)%H] for m in G) for u in G}
        conv={u:0 for u in G}
        for m in G:
            for t in G:
                conv[(-t*inv[m])%H]+=a[m]*b[t]
        assert q==conv; checks+=1
        mean=F(sum(a.values())*sum(b.values()),len(G))
        assert F(sum(q.values()),len(G))==mean; checks+=1
        var=sum((q[u]-mean)**2 for u in G)/len(G)
        subvar=sum((q[u]-mean)**2 for u in power6)/len(power6)
        assert subvar <= fibers[1]*var; checks+=1
        for d in range(2,H+1):
            if H%d: continue
            # Project by averaging over fibers u modulo d; characters induced mod d are precisely retained.
            groups={}
            for u in G: groups.setdefault(u%d,[]).append(u)
            assert len({len(v) for v in groups.values()})==1; checks+=1
            for r,v in groups.items():
                left=F(sum(q[u] for u in v),len(v))
                # exact sum of all pairs with t=-r*m mod d, divided by fiber size
                aa={};bb={}
                for m in G: aa[m%d]=aa.get(m%d,0)+a[m];bb[m%d]=bb.get(m%d,0)+b[m]
                right=F(sum(c*bb.get((-r*x)%d,0) for x,c in aa.items()),len(v))
                assert left==right; checks+=1
# Euler-factor ratio (H/phi)/S <= 1/C2
for p in [3,5,7,11,13,17,19,23,29,31]:
    assert F(p,p-1)/F(p-1,p-2)==1-F(1,(p-1)**2);checks+=1
for delta in [F(1,100),F(1,20),F(1,10),F(1,4)]:
    eta=delta/8
    assert -delta+2*eta < -delta/2;checks+=1
    assert -1+4*eta<0;checks+=1
print(f'{checks} exact finite checks passed. Analytic estimates not tested.')
