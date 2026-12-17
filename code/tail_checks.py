"""Deterministic diagnostics for E[X^2 1{|X|>B}]. No randomness or inference on the Nash exponent.
Uses mpmath 1.3.0. Direct integrals below are cross-checks, not intervals.
"""
import mpmath as m
m.mp.dps=55
q=m.mpf

def require(ok):
    if not ok:
        raise ArithmeticError('tail identity')

def exponential(b):
    return m.exp(-1-b)*(b*b+2*b+2)

def student(b,nu):
    d=nu-2
    x=d/(d+b*b)
    return m.betainc(d/2,q('1.5'),0,x,regularized=True)

def student_direct(b,nu):
    # t = (b/x)^(nu-2), which removes the integrable endpoint singularity
    d=nu-2
    c=m.gamma((nu+1)/2)/(m.sqrt(m.pi*d)*m.gamma(nu/2))
    return 2*c*d**((nu+1)/2)*b**(-d)/d*m.quad(lambda t:(1+d*t**(2/d)/b**2)**(-(nu+1)/2),[0,1])

def normtail(b):
    return m.erfc(b/m.sqrt(2))+m.sqrt(2/m.pi)*b*m.exp(-b*b/2)

p=q('0.000001')
v2=1-p+p*10**6
def mixture(b):
    x=b*m.sqrt(v2)
    return ((1-p)*normtail(x)+p*10**6*normtail(x/1000))/v2

p0=1-m.polylog(2,q('.25'))
v=p0+m.zeta(2)
def many(b,jmax=160):
    # Sum complementary deficits from one. For j > jmax, the missing
    # deficit is at most x^3 * 2^(-3*jmax)/(7*v) using 1-T(y)<=y^3.
    x=b*m.sqrt(v)
    return (p0*normtail(x)+m.zeta(2)-
            m.fsum((1-normtail(x/(2**j)))/j**2 for j in range(1,jmax+1)))/v

require(0<p0<1 and abs(many(q(0))-1)<q('1e-45'))
require(abs(mixture(q(0))-1)<q('1e-45'))
for b in [q(1),q(4),q(16),q(256)]:
    direct=m.quad(lambda x:x**2*m.exp(-x-1),[b,b+2,b+10,b+40,m.inf])
    require(abs(exponential(b)-direct)<q('1e-40'))
    for nu in map(q,['2.1','2.5','2.9']):
        require(abs(student(b,nu)-student_direct(b,nu))<q('1e-40'))
print('PASS  12 Student comparisons, 4 exponential comparisons and two mixture normalizations')
print('Tail second moment, rounded diagnostics')
print('B             Exp-1       t(2.1)        t(2.5)        t(2.9)        two scales    many scales')
last=[q(1)]*6
for b in map(q,[1,4,16,256,4096,2**20]):
    row=[exponential(b),*[student(b,q(nu)) for nu in ['2.1','2.5','2.9']],mixture(b),many(b)]
    require(all(0<x<=y for x,y in zip(row,last)))
    require(abs(many(b,100)-many(b))<q('1e-45'))
    print(str(int(b)).ljust(9)+' '.join(m.nstr(x,8).ljust(13) for x in row))
    last=row
print('PASS  monotonicity at all cutoffs and independent truncation lengths')
