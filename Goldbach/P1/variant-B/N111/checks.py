from fractions import Fraction as F
from pathlib import Path
import itertools, math
def Q(x): return F.from_float(float.fromhex(x))
def dec(x,k=12):
    h=10**k
    z=-(-x.numerator*h//x.denominator)
    return f'{z//h}.{z%h:0{k}}'
cells=[(j,m) for j in range(11,20,2) for m in range(3,j-5)]
assert len(cells)==35
def read(name):
    res={};items={}
    for a in map(str.split,Path(name).read_text().splitlines()):
        if not a or a[0] not in ['CELL','ITEM']:continue
        c=(int(a[1]),int(a[2]))
        if c not in cells:continue
        if a[0]=='CELL':
            assert int(a[3])==c[0]-c[1] and c not in res
            res[c]=Q(a[-1])
        else:
            assert c not in items
            items[c]=list(map(Q,a[3:]))
    if name!='N109_run256.log':
        assert items.keys()==res.keys()
        for c,(w,b,t,e,z,*others) in items.items():
            assert min(w,b,t,e,z)>0 and z<=min(t,e)
            assert res[c]>=w+b+z
            if others:assert z<=min(others)
    return res,items
old,_=read('N109_run256.log')
pilot,_=read('pilot_energy.log');assert list(pilot)==[(13,3)]
base,t1=read('summed.log')
second,t2=read('strata.log')
assert set(cells)==set(old)==set(base)==set(second)
for c in cells:assert t1[c][:2]==t2[c][:2]
sel={(j,m):v for j,m,v in [map(int,t.split()) for t in open('select.txt')]}
assert set(sel)==set(cells)
for name in ['mass.log','submass.log','pilot_mass.log']:
    cnt=0
    for l in open(name):
        ch,g,z,k,n,s,a,r,d=l.split()
        g,z,k,n,s,a,r,d=map(int,[g,z,k,n,s,a,r,d])
        assert ch=='M' and z==76 and k>=77 and s==2**44 and g in [1,2] and 0<r<a<s and d==a-r
        if name=='mass.log' and (n+(k-77)//64,(k-77)//64) in cells:
            assert sel[n+(k-77)//64,(k-77)//64]==d;cnt+=1
    if name=='mass.log':assert cnt==35
lines=Path('unique.log').read_text().splitlines()
assert lines[0]=='STEP 64 J=573 G=512'
tab={(int(n),int(i)):Q(q) for _,n,i,q in map(str.split,lines[1:])}
assert len(tab)==11*208 and all(0<tab[n,i]<1 for n in range(6,17) for i in range(208))
# Exact singleton test. Form every admissible reverse sequence for small integer models.
def exhaust(C,N):
    got=set();seen=0
    def gen(u,v,left,parts,slack):
        nonlocal seen
        b=max(1,v+1)
        a=left-1
        for last in itertools.combinations_with_replacement(range(b,C-u+1),a):
            if sum(last)!=C-u:continue
            full=tuple(sorted(parts+last+(C-v,),reverse=True))
            assert len(full)==N and full[0]>full[1] and sum(full)==2*C-slack
            assert (slack,full) not in got
            got.add((slack,full))
            sums=[0]
            for x in full[1:]:sums += [u+x for u in sums]
            assert sum(1 for r in sums if C-slack<=r<=C)==1
            seen+=1
        for a in range(1,left-2):
            for batch in itertools.combinations_with_replacement(range(b,C//2-u+1),a):
                t=u+sum(batch)
                if 2*t<C:gen(v,t,left-a,parts+batch,slack)
    for slack in range(1,5):
        for s in range(slack+1):gen(s,slack-s,N,(),slack)
    return seen
print('Distinct integer singleton models checked',sum(exhaust(C,N) for C in [10,13,16] for N in [4,5,6,7]))
print('Q 10 given 1.5<=S<=1.5625',tab[10,24])
print('13,3 first strict test',dec(pilot[13,3]),'old',dec(old[13,3]))
print('35 old',dec(sum(old.values())),'base',dec(sum(base.values())),'singleton',dec(sum(second.values())))
print('sum of per-box improvements due to q, rounded up',dec(sum(u[5]-u[4] for u in t2.values())))
print('wings',dec(sum(a[0] for a in t1.values())),'tail',dec(sum(a[1] for a in t1.values())))
ans={c:min(base[c],second[c]) for c in cells}
print('select base', [c for c in cells if ans[c]<second[c]])
print('reduced vs N109',sum(ans[c]<old[c] for c in cells))
for j in range(11,20,2):
    print('layer',j,dec(sum(v for (a,b),v in ans.items() if a==j)))
total=sum(ans.values());bd=F('0.158715482')
print('total',total,dec(total))
print('improvement',sum(old.values())-total,dec(sum(old.values())-total))
print('excess',dec(total-bd))
print('conditional overall',dec(total+F('.001031936')+F('.213339078818763')+F('.126620972'),15))
print('sufficient-test',total<bd)
with open('ledger.tsv','w') as out:
 print('j','m','n','N109_up','reach_up','joint_up','chosen_up','chosen_exact','wing_exact','tinyt_exact',sep='\t',file=out)
 for j,m in cells:
    c=(j,m)
    print(j,m,j-m,dec(old[c]),dec(base[c]),dec(second[c]),dec(ans[c]),ans[c],*t1[c][:2],sep='\t',file=out)
