from fractions import Fraction as F
from pathlib import Path
import re
root=Path(__file__).resolve().parent
D=10**12
def ceil(x,d): return F(-(-x.numerator*d//x.denominator),d)
def dec(x,n=15):
    s=10**n; assert (x*s).denominator==1
    v=int(x*s); return f'{v//s}.{v%s:0{n}d}'
# Original outward-rounded frozen charges, N102 / Gemini N90.
per={"V3":F('.000122767114000'),"V5":F('.002635450913000'),"V7":F('.016118231402000'),"V9":F('.053071670000000'),"V11 m0":F('.035562695422000'),"V13 m0":F('.031092579760000'),"V15 m0":F('.015825589607849'),"V17 m0":F('.004266661140327'),"V19 m0":F('.000844983740587'),"V21..31":F('.049759330719000'),"nonroot":F('.004039119000000')}
assert sum(per.values())==F('.213339078818763')
new={int(l.split()[0]):F(l.split()[-1]) for l in (root/'rebuilt_N114_coarse.log').read_text().splitlines() if ' UP ' in l}
for j in (11,13,15):
    assert new[j]<per[f'V{j} m0'];per[f'V{j} m0']=new[j]
# Exact N89 binary upper endpoints, plus the active N83 cell replay.
vals={}
for l in (root/'N89_primary_rebuilt.upper').read_text().splitlines():
    if l.startswith('CELL '):
        m,j,h=re.search(r'm=(\d+) j=(\d+).*?hex=([^ ]+)',l).groups(); vals[(int(j),int(m))]=ceil(F.from_float(float.fromhex(h)),10**9)
assert set(vals)=={(j,m) for j in range(11,20,2) for m in (1,2)}
s=(root/'n83_m2_j11.log').read_text().splitlines()[0].split()[-1]
assert F(s)<=F('.022515793'); vals[(11,2)]=F('.022515793')
assert sum(vals.values())==F('.126620972')
# Every m>=3 nonzero cell. Cases n<=1 vanish by compact support and total sum.
more={}
for l in (root/'rebuilt_N103_check.upper').read_text().splitlines():
    if l.startswith('CELL '):
        s=l.split();j,m,n=map(int,s[1:4]);assert j==m+n and (j,m) not in more
        more[j,m]=F.from_float(float.fromhex(s[-1]))
assert set(more)=={(j,m) for j in range(11,20,2) for m in range(3,j-1)} and len(more)==55
u3=ceil(sum(more.values()),10**12);assert u3==F('.190189173781')
p=sum(per.values());u12=sum(vals.values());T=p+u12+u3;target=F('.499707469')
for k,v in per.items():print('PER',k,dec(v))
for k,v in sorted(vals.items()):print('M12',*k,dec(v))
print('M3 exact',sum(more.values()))
for k,v in [('peripheral',p),('m12',u12),('m3',u3),('TOTAL',T),('TARGET',target),('MARGIN',target-T)]:print(k,dec(v))
assert T==F('.496281440277914') and T<target
print('PASS simplified exact ledger, no N111/N105--N110 dependencies')
