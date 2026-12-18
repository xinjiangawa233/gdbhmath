"""Reconcile archived endpoints only. Run without -O."""
from fractions import Fraction as F
from pathlib import Path
from csv import DictReader
from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

root = Path(__file__).resolve().parent
with redirect_stdout(StringIO()):
    A = run_path(str(root.parent/'ledger/simplified_ledger.py'))
cells = A['more']
hard = {}
with (root/'N111/ledger.tsv').open() as f:
    for row in DictReader(f, delimiter='\t'):
        j,m,n = (int(row[k]) for k in ('j','m','n'))
        assert j == m+n and (j,m) not in hard
        hard[j,m] = F(row['chosen_exact'])
assert set(hard) == {k for k in cells if k[0]-k[1]>=6}
easy = set(cells)-set(hard)
assert (len(hard),len(easy)) == (35,20)
h = A['ceil'](sum(hard.values()),10**12)
e = A['ceil'](sum(cells[k] for k in easy),10**9)
assert (h,e)==(F('.171087004635'),F('.001031936'))
per=A['per'].copy()
for line in (root/'N114/integer_run.log').read_text().splitlines():
    j=line.split()[0]
    if j in ('11','13','15'):
        per['V'+j+' m0']=F(line.split()[-1])
outer=sum(per.values())
total=outer+A['u12']+h+e
assert total==F('.477616577026914')
assert A['T']-total==(A['p']-outer)+(A['u3']-h-e)
for label,x in [('outer',outer),('low',A['u12']),('35',h),('20',e),('B candidate',total),('margin',A['target']-total),('A minus B',A['T']-total)]:
    print(label,A['dec'](x))
