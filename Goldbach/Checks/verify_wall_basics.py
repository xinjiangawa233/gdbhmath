"""Exact finite checks, not asymptotic proofs. Python 3 standard library."""
from collections import Counter
from fractions import Fraction
from itertools import product, combinations
from math import isqrt, prod

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))

def tv(p, q):
    return sum(abs(p.get(k,0)-q.get(k,0)) for k in p.keys()|q.keys())/2

N = 2**20
a,b,c,d=393287,655289,511229,537347
assert a+b==c+d==N and c==37*41*337
assert all(prime(n) for n in (a,b,d,37,41,337))
assert all(3*N<=8*n<=5*N for n in (a,b,c,d))
assert all(n % j for n in (a,b,c,d) for j in range(2,33))
print("PASS real integer local signature witness", (a,b), (c,d))

def pattern(m, ps):
    return tuple(tuple(sorted({m%p,(-m)%p})) for p in ps)

cases=0
for ps in ((3,), (3,5), (3,5,7), (5,7,11)):
    Q=prod(ps)
    u={k:Fraction(1,Q) for k in range(Q)}
    upc=Counter(pattern(k,ps) for k in range(Q))
    up={k:Fraction(v,Q) for k,v in upc.items()}
    for X in range(2, min(2*Q+1,300)):
        counts=Counter(m%Q for m in range(X,2*X))
        p={k:Fraction(v,X) for k,v in counts.items()}
        b=X%Q
        assert tv(p,u)==Fraction(b*(Q-b),X*Q)
        pc=Counter(pattern(m,ps) for m in range(X,2*X))
        p2={k:Fraction(v,X) for k,v in pc.items()}
        assert max(Fraction(0),1-Fraction(X*2**len(ps),Q))<=tv(p2,up)<=tv(p,u)
        cases+=1
print("PASS exact CRT TV and reflection bounds:", cases, "cases")

# Exact finite reflection covering capacity, including a possible midpoint.
cases=0
for L in range(1,11):
    for a in range(L+1):
        best=min(sum((L-1-i) in A for i in A)
                 for A in map(set,combinations(range(L),a)))
        assert best==max(0,2*a-L)
        cases+=1
print("PASS reflection overlap lower bound:", cases, "cases")
