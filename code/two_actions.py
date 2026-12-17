"""Two-action replay for the exact conditional convolution and its determinant.
Uses no input data or random draws. Floating point is diagnostic only.
For each law we take two explicit 2 x 2 matrices from its parametrization.
"""
from math import sqrt, pi, exp, erf, erfc, cos, sin, isclose


def Phi(z):
    return erfc(-z / sqrt(2)) / 2


def phi(z):
    return exp(-z*z/2) / sqrt(2*pi)


def simpson(f, count=8192):
    dx = pi/(2*count)
    return dx/3 * (f(0.) + f(pi/2) + sum((4 if k % 2 else 2)*f(dx*k) for k in range(1,count)))


def side(matrix, t):
    # The operator is A or B^T, its rows are own actions.
    s = sqrt(1-t*t)
    d0,d1 = (t*(a-b)/sqrt(2) for a,b in zip(*matrix))
    u,v = Phi(d0/s),Phi(d1/s)
    mixed = u*(1-v) + (1-u)*v
    # H^T times the two active scores, and their angular derivative.
    def kernel(theta, marked):
        m = d0*cos(theta) + d1*sin(theta)
        a = -d0*sin(theta) + d1*cos(theta)
        # E |a + s Z| and division by the Gaussian chi mean
        D = (2*s*phi(a/s) + a*erf(a/(s*sqrt(2))))/sqrt(2/pi)
        return phi(m/s)/s * (sqrt(2/pi) if not marked else D*sqrt(2/pi))
    exact = simpson(lambda theta:kernel(theta,True))
    bare = simpson(lambda theta:kernel(theta,False))
    if not isclose(mixed,exact,abs_tol=1e-11,rel_tol=1e-11):
        raise ValueError((mixed,exact))
    return [[u,v],[1-u,1-v]],mixed,exact,bare


def test_game(name, values):
    A = [values[0:2],values[2:4]]
    Bt = [values[4:6],values[6:8]]
    for t in (0.,.45,.9,.98):
        a,l,dl,bl = side(A,t)
        b,r,dr,br = side(Bt,t)
        pure = sum(a[i][j]*b[j][i] for i in range(2) for j in range(2))
        direct = pure+l*r
        jac = pure+dl*dr
        qhat = 1+pure+bl*br
        if not isclose(direct,jac,abs_tol=1e-10):
            raise ValueError((name,t))
        if t == 0 or name == 'zero':
            assert isclose(direct,1.25,abs_tol=1e-11)
            assert isclose(qhat,2+.25/(1-t*t),abs_tol=1e-10)
        print(f'{name:12} {t:.2f} {direct:.10f} {jac:.10f} {qhat:.10f} {abs(direct-jac):.2e}')


if __name__ == '__main__':
    u = [sqrt(3)*x/10 for x in [9,-8,-3,5,6,-9,-5,4]]
    v = [sqrt(3)*x/10 for x in [-2,2,7,-6,-3,8,-9,1]]
    z = [.1,-1.4,.68,.9,-.1,.64,-.87,-.5]
    c = [1,0,0,0,0,0,1,0]
    print('case         t    direct T_tN  Rice T_tN    Qhat         abs error')
    test_game('zero',[0.]*8)
    test_game('uniform',u)
    test_game('skew',[(x+y*y-1)/sqrt(1.8) for x,y in zip(u,v)])
    test_game('mixture',[(3*(x-.1)+.2*y)/sqrt(.85) for x,y in zip(c,z)])
    test_game('normal',z)
    print('PASS 40 one-side and 20 two-side floating point comparisons')
