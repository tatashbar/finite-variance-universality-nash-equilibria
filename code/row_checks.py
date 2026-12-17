"""Finite rational checks for three reductions in the proof. Uses only the standard library."""
from itertools import product
from fractions import Fraction as F
from math import prod, comb
from collections import defaultdict

def require(x):
    if not x:
        raise ArithmeticError("identity failed")

# A nonsymmetric centered bounded example, E(Y^2)=2, R=2.
law = [(-1,F(2,3)),(2,F(1,3))]
joint = {(y,s):p*(1+F(s*y,2))/2 for y,p in law for s in (-1,1)}
for s in (-1,1):
    require(sum(joint[y,s] for y,_ in law)==F(1,2))
    require(sum(y*joint[y,s] for y,_ in law)==F(s,2))
# Saturate the coefficients in each coordinate. This tests the expected
# maximum inequality, independently of any asymptotic separation hypothesis.
vectors = [(5,-1,2,0,-1),(-2,-5,-4,1,0),(1,3,-1,2,6),(1,1,1,-3,0)]
def average(law, vec):
    return sum(prod(p for y,p in outcome)*max(sum(y*z for (y,p),z in zip(outcome,w)) for w in vec)
               for outcome in product(law,repeat=5))
signs=[(-1,F(1,2)),(1,F(1,2))]
full=average(law,vectors)
sym=average(signs,vectors)
require(full>=sym)
values=[sym]
for cap in range(5,0,-1):
    vec=[tuple(max(-cap,min(cap,x)) for x in v) for v in vectors]
    values.append(average(signs,vec))
    require(values[-1]<=values[-2])
print('PASS  conditional sign means and Jensen',full,sym)
print('PASS  expected maxima after clipping',*[str(x) for x in values])

# First winner by crossing, then smallest label index. Exact weighted
# enumeration checks independence and centering of the winner's remainder.
scores=[[-3,1,2,1,-2,4],[2,-1,3,-2,1,-1],[1,1,-1,1,2,1]]
targets=[4,3,5]
def check_runs(t):
    group=defaultdict(lambda:[F(0),F(0),F(0)])
    mass=F(0)
    for o in product(law,repeat=6):
        y=[v for v,p in o]
        p=prod(p for v,p in o)
        winner=None
        for k in range(7):
            for i,row in enumerate(scores):
                z=sum(y[j]*row[j] for j in range(k))
                if z>=t[i]:
                    winner=(i,k)
                    break
            if winner is not None:
                break
        if winner is None:
            continue
        require(0<=z-t[i]<=2*max(map(abs,row)))
        r=sum(y[j]*row[j] for j in range(k,6))
        a=group[(i,k,tuple(y[:k]))]
        a[0]+=p
        a[1]+=p*r
        a[2]+=p*r*r
        mass+=p
    for (i,k,x),(p,s,q) in group.items():
        require(s==0 and q==2*p*sum(j*j for j in scores[i][k:]))
    print('PASS  crossing prefixes',len(group),'probability',mass)
check_runs(targets)
check_runs([0,3,5])

# Pythagorean frames give exact radial cancellation even at enormous
# displacements in the direction perpendicular to the test direction.
cases=0
for a,b,c in [(3,4,5),(5,12,13),(8,15,17)]:
    x,y=F(a,c),F(b,c)
    for m in [0,1,-1,10**50,-10**50]:
        for beta in [F(1,7),-3,0,17]:
            for r in [F(1),F(7,4),F(2)]:
                q=m+(1 if m>=0 else -1)*r
                dx=-(q-m)*y-beta*x
                dy=(q-m)*x-beta*y
                require(dx*dx+dy*dy==r*r+beta*beta)
                require(abs(q)>=1 and 1/abs(q)*abs(q)==1)
                cases+=1
print('PASS  translated radial tests',cases)

# A fixed variance-one AC mixture with infinitely many scales is tested
# separately in tail_checks.py. Here check the combinatorial masking step.
for n in range(1,11):
    for p in [F(1,7),F(1,2),F(9,10)]:
        for k in range(1,n+1):
            prob=sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))
            require(prob<=comb(n,k)*p**k)
print('PASS  165 binomial bounds')
