from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import log,exp

def marks(xs,k,half=False):
    subs=list(range(1<<len(xs)))
    sums={b:sum((v for i,v in enumerate(xs) if b>>i&1),F(0)) for b in subs}
    c=Counter()
    for bs in product(subs,repeat=k):
        u=0
        for b in bs:u|=b
        if half and sums[u]>=F(1,2):continue
        c[tuple(sums[b] for b in bs)+(sums[u],)]+=1
    return c
n=0
for w in range(1,5):
    for k in range(1,5):
        if w*k>14:continue
        # lcm as bitwise union
        count=0
        for bs in product(range(1<<w),repeat=k):
            u=0
            for b in bs:u|=b
            count+=u==(1<<w)-1
        assert count==(2**k-1)**w;n+=1
for i in range(30,32):
    for j in range(33,35):
        xs=[F(i,100),F(j,100),1-F(i+j,100)]
        for k in range(1,5):
            o=Counter({a:v for a,v in marks(xs,k,True).items()})
            for a,v in marks([F(1)],k,True).items():o[a]+=2*v
            e=Counter()
            for a in xs:e.update(marks([a,1-a],k,True))
            assert o==e;n+=1
# partition of actual coordinates by membership pattern; compare full cell pushforward
xs=[F(1,10),F(2,10),F(3,10),F(4,10)]
for k in range(1,4):
    direct=marks(xs,k)
    from_cells=Counter()
    for patterns in product(range(1<<k),repeat=len(xs)):
        masses=[F(0)]*(1<<k)
        for v,b in zip(xs,patterns):masses[b]+=v
        out=tuple(sum((masses[b] for b in range(1<<k) if b>>j&1),F(0)) for j in range(k))+(1-masses[0],)
        from_cells[out]+=1
    assert direct==from_cells;n+=1
assert F(30+33,100)>F(1,2)
assert F(31+34,100)+F(1,10)<1
assert F(4999,10000)+F(499,1000)+2*F(2,10000)<1
assert F(499,1000)+F(2,10000)<F(1,2)
print(f'{n} exact combinatorial checks + 4 rational exponent checks passed')
print('separator: -2*kappa/3 * exp(-gamma) * log(5/4)')
print('approximate coefficient at kappa=1/50000:',-2/150000*exp(-0.5772156649015329)*log(1.25))
