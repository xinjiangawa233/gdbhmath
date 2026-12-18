"""Check only the rounding and final addition, conditional on the input bounds."""
from fractions import Fraction as Q
parts = list(map(Q, ['0.179471294496914','0.126620972','0.190189173781']))
assert Q(28740575349345292379851,151115727451828646838272) <= parts[2]
assert sum(parts) == Q('0.496281440277914')
assert Q('0.499707469')-sum(parts) == Q('0.003426028722086')
print('PASS: final addition and upward rounding only')
