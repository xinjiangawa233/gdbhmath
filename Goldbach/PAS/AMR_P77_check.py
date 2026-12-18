"""Finite algebra diagnostics only; not a proof of asymptotic estimates."""
from collections import defaultdict
from itertools import product, permutations
from math import prod, log2, pi
from cmath import exp
from random import Random

def factor(n):
    d = defaultdict(int)
    p = 2
    while p*p <= n:
        while n % p == 0:
            d[p] += 1
            n //= p
        p += 1
    if n > 1:
        d[n] += 1
    return d

def transport(xs, ys):
    k=len(xs); a=[[1]*k for _ in range(k)]
    fs=[factor(x) for x in xs]; gs=[factor(y) for y in ys]
    for p in factor(prod(xs)):
        u=[f[p] for f in fs]; v=[g[p] for g in gs]
        for i in range(k):
            for j in range(k):
                t=min(u[i],v[j]); a[i][j]*=p**t
                u[i]-=t;v[j]-=t
        assert not any(u+v)
    return a

def components(k, edges):
    pa=list(range(2*k)); tree=[]; free=[]
    def root(i):
        while i!=pa[i]: i=pa[i]
        return i
    for i,j in edges:
        a,b=root(i),root(j+k)
        if a!=b: pa[a]=b;tree.append((i,j))
        else: free.append((i,j))
    return len(set(root(i) for i in range(2*k))),tree,free

nt=0; pairs=0
for k in (2,3):
    table=defaultdict(list)
    for ns in product(range(9,30,2), repeat=k): table[prod(ns)].append(ns)
    for group in table.values():
        for xs in group:
            for ys in group:
                a=transport(xs,ys)
                assert [prod(row) for row in a]==list(xs)
                assert [prod(a[i][j] for i in range(k)) for j in range(k)]==list(ys)
                es=[(i,j) for i in range(k) for j in range(k) if a[i][j]>1]
                c,tree,free=components(k,es); assert len(free)==len(es)-2*k+c
                if sorted(xs)!=sorted(ys):
                    assert c<=k-1;nt+=1
                pairs+=1
assert nt>0
print("transport / component bound:",pairs,"equal-products;",nt,"nontrivial tuples PASS")

rng=Random(77); total=0
for k in (1,2,3):
    for bits in product((0,1),repeat=k*k):
        es=[(i,j) for i in range(k) for j in range(k) if bits[i*k+j]]
        if len({i for i,j in es})<k or len({j for i,j in es})<k:continue
        c,tree,free=components(k,es)
        assert len(tree)==2*k-c and len(free)==len(es)-2*k+c
        val={e:rng.randrange(4,12) for e in es}
        s={v:0 for v in range(2*k)}
        for (i,j),x in val.items():s[i]+=x;s[k+j]+=x
        for i,j in free:s[i]-=val[i,j];s[k+j]-=val[i,j]
        t=set(tree);sol={}
        while t:
            adj={v:[] for v in range(2*k)}
            for i,j in t:adj[i].append((i,j));adj[k+j].append((i,j))
            v=next(v for v in adj if len(adj[v])==1)
            e=adj[v][0];i,j=e;x=s[v];sol[e]=x;s[i]-=x;s[k+j]-=x;t.remove(e)
        assert not any(s.values()) and all(sol[e]==val[e] for e in tree)
        total+=1
print("forest recovery:",total,"nonisolated bipartite graphs PASS")

# Direct odd-character average for H=2^r, represented by (-1)^s * 5^t.
H=2048; M=H//4
coord={}
v=1
for t in range(M):
    coord[v]=(1,t);coord[(-v)%H]=(-1,t);v=v*5%H
assert len(coord)==H//2
S=[5,7,9] # tight compact interval; 2*10^3 < H
w=[{5:1+2j,7:2-1j,9:3j},{5:-1j,7:2+3j,9:-1+2j}]
for p,q in [(1,0),(1,1),(2,1),(2,2),(3,3)]:
    ii=[i%2 for i in range(p)];jj=[(j+1)%2 for j in range(q)]
    direct=0j
    for t in range(M):
        zz=[sum(win[n]*coord[n][0]*exp(2j*pi*t*coord[n][1]/M) for n in S) for win in w]
        direct+=prod(zz[i] for i in ii)*prod(zz[j].conjugate() for j in jj)
    direct/=M
    integer=0j; signed_mod=0j
    for xs in product(S,repeat=p):
        for ys in product(S,repeat=q):
            a,b=prod(xs),prod(ys)
            c=prod(w[i][n] for i,n in zip(ii,xs))*prod(w[j][n].conjugate() for j,n in zip(jj,ys))
            integer+=c*(a==b);signed_mod+=c*((a-b)%H==0)-c*((a+b)%H==0)
    assert signed_mod==integer
    assert abs(direct-integer)<1e-6*max(1,abs(integer))
    if p!=q: assert integer==0
    print("odd character direct / integer matching",p,q,"PASS")
print("All finite diagnostics PASS; no WRAP or asymptotic claim.")
