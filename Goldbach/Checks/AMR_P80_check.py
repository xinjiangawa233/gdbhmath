from fractions import Fraction as F
from itertools import product
from math import prod,gcd
def test(k,h,N):
    P=[2,3,5,7]
    def weight(n):
        return prod(F(p,p-1) if n%p else 0 for p in P)
    def tuples(r,M):
        if r==0:yield ();return
        for a in range(1,M+1):
            for z in tuples(r-1,M//a):yield (a,)+z
    d=[0]+[1]*(N+abs(h))
    for _ in range(k-1):
        u=[0]*len(d)
        for i in range(1,len(d)):
            for j in range(i,len(d),i):u[j]+=d[i]
        d=u
    target=sum(weight(n)*d[n+h] for n in range(1,N+1) if n+h>0)
    got=0
    for j in range(k):
        for t in tuples(k-1,N+h):
            r=prod(t)
            lo=max(1,(h//r)+1,max(t[:j],default=0)+1,max(t[j:],default=1))
            hi=(N+h)//r
            if hi<lo:continue
            if any(r%p==h%p==0 for p in P):continue
            avg=prod(F(p,p-1) for p in P if r%p==0)
            total=sum(weight(r*m-h) for m in range(lo,hi+1))
            got+=total
            period=prod(p for p in P if r%p)
            assert sum(weight(r*m-h) for m in range(period))==period*avg
    assert got==target
for k in range(1,5):
    for h in [-6,-1,2,5]:test(k,h,50)
print('PASS 16 ordered factor partitions, signed shifts and CRT means')
