from fractions import Fraction as Q
from collections import defaultdict
from itertools import combinations

def marks(xs):
    c=defaultdict(int)
    for k in range(len(xs)+1):
        for subset in combinations(xs,k):
            s=sum(subset,Q(0))
            if s<Q(1,2):c[s]+=1
    return dict(c)
def D(xs,g):
    return sum(((-1)**k*g(sum(ss,Q(0))) for k in range(len(xs)+1) for ss in combinations(xs,k)),Q(0))
def sign(xs):return (-1)**len(xs)
def pools(xs):
    return [(xs,Q(1,3)),((Q(1),),Q(2,3))], [((x,1-x),Q(1,3)) for x in xs]
def mean_marks(P):
    c=defaultdict(Q)
    for x,w in P:
        for s,n in marks(x).items():c[s]+=w*n
    return dict(c)
def joint(P,Qp):
    return [(x,y,wx*wy/2) for x,wx in P for y,wy in Qp]
def test(P,which):
    out=defaultdict(Q)
    for x,y,w in P:
        v=1 if which==0 else sign(x) if which==1 else sign(y)
        for a,na in marks(x).items():
            for b,nb in marks(y).items():out[a,b]+=w*v*na*nb
    return {k:v for k,v in out.items() if v}
# f is the exact frozen N27 on the only arguments used in the left list.
def f(x):
    if x<=Q(157,320):return Q(1,2)-x
    if x>=Q(1,2):return Q(0)
    raise AssertionError('outside certified linear/zero region')
def B(x,eps):
    t=abs(x-Q(1,2))
    if t<=eps/2:return Q(1)
    if t>=eps:return Q(0)
    u=2*t/eps-1
    return 1-3*u*u+2*u*u*u
count=0
for i in range(1,20):
    xs=(Q(1,3)-Q(i,10000),Q(1,3),Q(1,3)+Q(i,10000))
    for den in (21,30,50,100,1000,10000):
        eps=Q(1,den)
        a=Q(1,2)-eps/3
        for j in range(1,6):
            b=(1-a)/2-Q(j,100)*eps
            ys=(a,b,1-a-b)
            Lp,Lm=pools(xs);Rp,Rm=pools(ys)
            assert mean_marks(Lp)==mean_marks(Lm)
            assert mean_marks(Rp)==mean_marks(Rm)
            A=joint(Lp,Rp)+joint(Lm,Rm); C=joint(Lp,Rm)+joint(Lm,Rp)
            assert test(A,0)==test(C,0)
            for k in (1,2):assert test(A,k)==test(C,k)=={}
            def val(P):return sum((w*sign(x)*D(x,f)*D(y,lambda t:B(t,eps)) for x,y,w in P),Q(0))
            assert val(A)==-Q(1,9) and val(C)==Q(1,9)
            count+=1
print(f'{count} exact rational model checks passed; target values -1/9 and +1/9.')
