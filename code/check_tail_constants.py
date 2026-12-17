"""Exact rational checks of constants used in the all-threshold cover.

Run with Python 3.8 or later. All acceptance tests use Fraction arithmetic.
The scalar bounds are inputs rounded outward from the baseline root check.
"""
from fractions import Fraction as F
from math import factorial


def check(test, message):
    if not test:
        raise ArithmeticError(message)


def atan_inv(x, degree):
    return sum(F((-1)**j, (2*j+1)*x**(2*j+1)) for j in range(degree+1))


# Alternating brackets and Machin's identity for pi.
pi_lo = 16*atan_inv(5, 19) - 4*atan_inv(239, 20)
pi_hi = 16*atan_inv(5, 20) - 4*atan_inv(239, 19)
c = F(".7978845608028655")
check(pi_lo < pi_hi and c*c*pi_lo > 2, "half-normal normalization")

# The degree-100 Taylor polynomial of exp(-x) is an upper bound for
# every x >= 0, by the Lagrange remainder with negative sign.
bounds = [F(float(a)) for a in (".683", ".272", ".043", ".00264", ".000063", ".0000006")]
for i, budget in enumerate(bounds, 1):
    area = sum(F((-1)**j * (i**(2*j+1)-(i-1)**(2*j+1)),
                 2**j*(2*j+1)*factorial(j)) for j in range(101))
    check(c*area < budget, "half-normal bin %d" % i)
print("PASS  All six half-normal bin probabilities")

density6 = c*sum(F((-18)**j, factorial(j)) for j in range(101))
prob6 = density6/6  # Mills' inequality
check(0 < prob6 < F(".0000000021"), "Mills bound")
# E [(43 + 31 H^2) 1{max(|H|,|Z|)>6}] by union and integration by parts.
check(2*(43+31)*prob6+31*6*density6 < F(".0000027"), "upper-tail integral")
print("PASS  Outside the six bins, the score charge is below 0.0000027")

# Coefficients derived from the baseline D=1 root enclosures.
s0, lam0, mu0 = F(".6037"), F(".2521"), F(".04055")
check(F(3.31)**2*s0**2*lam0 > 1 and 25*mu0 > 1, "M and Q scales")
# t_0 < .402, .969 < v_0 < .971, and s_0 < .604 are direct inputs.
check(c < F(.81), "normal ray mean at zero")
check(2*F(.708)**2 > 1, "positive-part norm")
# alpha=(T_*+s)/sqrt(lambda), beta=s/sqrt(lambda).
check(F(".04056")*(1+F(".604")**2) < F(".236")**2, "T_*")
check(F(".254")**2 < F(".06489"), "lambda")
check(F(".236")+F(".46875") < F("2.88")*F(".254")
      and F(".71875") < F("2.88")*F(".254"), "alpha")
check(F(".46875") < F("1.92")*F(".254"), "positive beta")
check(F("1.92")*F("3.31") < F("6.4")
      and F("2.88")+F("1.92")*F("3.31")*F(".402") < F("5.5"),
      "growth of positive c_site")
check(F("1.81")+F("6.4")**2 < 43 and F("5.5")**2 < 31, "log envelope")
check(sum(F(1.81)**j/factorial(j) for j in range(12)) > 6, "log six")
check(F(.402) > F(".4011") and F(.604) > F(".6038")
      and F(.969) < F(".9702") < F(".9703") < F(.971),
      "rounded D=1 root bounds")
print("PASS  Elementary coefficient bounds and positive-part envelope")

# L(m/sqrt(p)) is convex in m. It equals (p-.25)/2 at m=0.
# At m=.45 and 1 the relevant upper branch is
# m*(sqrt(.38/p)-1)+(p-.38)/2, with p in [pl,ph].
pl, ph = F(".303506123819"), F(".303506123822")
r = F("1.119")
check(r*r*pl > F(".38"), "upper ratio")
check(F(.45)**2 > F(".38")*ph, "upper branch")
check((ph-F(".25"))/2 < F(.027)
      and F(.45)*(r-1)+(ph-F(".38"))/2 < F(.027)
      and (r-1)+(ph-F(".38"))/2 < F(.09), "L bounds")
print("PASS  L at mass up to 0.45 and over the full interval")
