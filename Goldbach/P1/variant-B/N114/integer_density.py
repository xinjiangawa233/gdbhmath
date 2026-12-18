# Exact integer upper density table. No libm, IEEE-754 or inherited derivative bounds.
from itertools import accumulate
from fractions import Fraction as F
import sys
G=int(sys.argv[1]); D=2**52; END=1000*G; N=15
W=[[0]*END,[0]*G+[(D*G+i-1)//i for i in range(G,END)]]
for k in range(2,N+1):
    p=[0]+list(accumulate(W[-1]));z=[0]*END
    for i in range(k*G,END):z[i]=(p[i-G+1]+i-1)//i
    W.append(z)
for n in (7,9,11,13,15):
    a=490*G+5*G//8; b=509*G+3*G//8
    B=max(sum(W[k][i]*W[n-k][END-i-1] for k in range(1,n)) for i in range(a,b))
    # use rational strings (exact), no conversion to binary64
    print(n,'0',F(B,D*D),F(W[n][-1],D))
