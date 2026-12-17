"""Cross-check inputs and printed results. This does not re-certify the integrals."""
from fractions import Fraction as Q
from pathlib import Path
import re
from decimal import Decimal as D

root = Path(__file__).resolve().parents[1]
log = (root/'gaussian/rs_root.txt').read_text()
cpp = (root/'code/cover.cpp').read_text()
local = (root/'code/local_shared.cpp').read_text()
checks = root/'checks'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def within(name, center, radius):
    match = re.search('^' + re.escape(name) + r' \[([^,]*), ([^\]]*)\]', log, re.M)
    a, b = map(Q, match.groups())
    c, r = Q(float(center)), Q(float(radius))
    check(c-r < a <= b < c+r, name)


# These are printed endpoints of the Gaussian v1.1 run (gaussian/rs_root.txt), compared with the
# exact rationals represented by the C++ literals, before outward padding.
for label, center, radius in [
        ('s', '.603777635988475', '5.01e-13'),
        ('p', '.30350612382064', '7.e-13'),
        ('v', '.97029416842021', '5.1e-13'),
        ('lambda_D1', '.25214336224089', '7.5e-13'),
        ('mu_D1', '.040555454054657', '2.3e-13')]:
    check('pad('+center+','+radius+')' in cpp, 'missing cover input')
    within(label, center, radius)
for label, center, radius in [
        ('p', '.3035061238', '1.e-9'),
        ('q1', '5.2049209083', '2.e-9'),
        ('q0', '1.3905273741', '1.e-9'),
        ('lambda', '.0661031328', '1.e-10'),
        ('mu', '.0106322155', '1.e-10'),
        ('nu', '1.8950303507', '2.e-10')]:
    check('bin('+center+')+pm('+radius+')' in local, 'missing local input')
    within(label, center, radius)
print("PASS  All 11 scalar interval inputs contain the printed root bounds")
for slope in ('1.00994503','.15113901','.38990492','.29700624','.78519216','1.56588052'):
    check('coef('+slope+')' in local and 'a('+slope+')' in cpp, slope)
    check(abs(Q(slope)-Q(float(slope))) < Q(float('1e-13')), slope)
check('gam-Ar/Br' in cpp, 'projected correlation normalization')
check('1.e-13' in cpp and '1.e-12' in local, 'slope padding')
print("PASS  Six slope magnitudes, decimal allowance and A/B projection expression")

pivots = re.findall(r'^max pivot (.*)$', (checks/'local_shared.txt').read_text(), re.M)
check(len(pivots)==2 and max(map(D,pivots)) < D('-.08316'), 'local curvature')
print("PASS  Both printed pivot maxima below -0.08316")
target = D.from_float(float(re.search('const double target0=([.0-9]+)',cpp).group(1)))
half = D('.27724911574')/2
total = 0
for name, expected in [('global',(2237,55297,37,1197,41,29,0)),
                       ('inner',(294,11574,10,145,0,0,0))]:
    contents = (checks/(name+'.log')).read_text()
    line, = (line for line in contents.splitlines() if line.startswith('vertices '))
    numbers, upper = line.split('largest upper ')
    counts = tuple(map(int,re.findall(r'\d+',numbers)))
    check(counts==expected and 'PASS:' in contents, name)
    check(line in (checks/'replay.log').read_text(), 'second replay '+name)
    check(D(upper)+D('1e-15') < target < half, name+' margin')
    total += counts[1]
    print("PASS ", name, "printed margin below half the stated lower endpoint", half-D(upper))
check(total==66871, 'total calls')
print("PASS ",total,"calls across the two covers in each complete run")
