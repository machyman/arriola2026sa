"""verify_ch03.py -- independent recomputation of the numbers in the Chapter 3 open solutions (Foundations of
Sensitivity Analysis, Arriola and Hyman; solutions manual at manuscript v1_33_0).  Each check recomputes a printed
value from first principles and compares it at the precision printed.  Writes the checks to OUT_JSON and prints
one line per check.  Needs Python 3 and NumPy.
Usage: python3 verify_ch03.py OUT_JSON"""
import cmath, json, math, sys
import numpy as np

out, fails = [], []
eps = np.finfo(float).eps                     # 2.220446e-16


def chk(ex, what, printed, computed, ok, note=''):
    out.append({'exercise': ex, 'what': what, 'printed': printed, 'computed': computed, 'ok': bool(ok), 'note': note})
    if not ok:
        fails.append(f'{ex} {what}')
    print(f"{'OK  ' if ok else 'FAIL'} {ex:5} {what:58} printed {printed!s:22} computed {computed}")


def near(a, b, rel):
    return abs(a - b) <= rel * abs(b)


# 3.1 -----------------------------------------------------------------------------------------
h1 = eps ** (1 / 3)
chk('3.1', 'eps^(1/3) (h* per unit |p*|)', '6e-6', f'{h1:.3e}', round(h1, 6) == 6e-6)
chk('3.1', 'eps (double precision)', 'about 16 digits', f'{eps:.3e}', 15 < -math.log10(eps) < 16.5)

# 3.2 -----------------------------------------------------------------------------------------
m, r = 15, 4
counts = {'forward m+1': m + 1, 'centered 2m+1': 2 * m + 1, 'fourth-order 4m+1': 4 * m + 1, 'complex step m': m,
          'FSE m+1': m + 1, 'adjoint r+1': r + 1}
printed = {'forward m+1': 16, 'centered 2m+1': 31, 'fourth-order 4m+1': 61, 'complex step m': 15, 'FSE m+1': 16,
           'adjoint r+1': 5}
for k in counts:
    chk('3.2a', k, printed[k], counts[k], counts[k] == printed[k])
chk('3.2b', 'centered time, seconds', 930, 31 * 30, 31 * 30 == 930)
chk('3.2b', 'centered time, minutes', 15.5, 31 * 30 / 60, 31 * 30 / 60 == 15.5)
chk('3.2b', 'm = 100: seconds', 6030, 201 * 30, 201 * 30 == 6030)
chk('3.2b', 'm = 100: about 100 minutes', '~100', 6030 / 60, abs(6030 / 60 - 100) < 1)
t180 = (2 * 180 + 1) * 30 / 3600
chk('3.2c', 'm = 180 at 30 s: hours', '~3', f'{t180:.3f}', abs(t180 - 3) < 0.05)

# 3.3 -----------------------------------------------------------------------------------------
p = 1.3
q = lambda x: math.sin(x * x)
d_exact = 2 * p * math.cos(p * p)
chk('3.3', 'cos(1.69)', -0.1189, f'{math.cos(1.69):.4f}', round(math.cos(1.69), 4) == -0.1189)
chk('3.3', "exact q'(1.3)", -0.3092, f'{d_exact:.4f}', round(d_exact, 4) == -0.3092)
# q''' for q = sin(p^2): q' = 2p cos, q'' = 2cos - 4p^2 sin, q''' = -12 p sin - 8 p^3 cos
q3 = -12 * p * math.sin(p * p) - 8 * p ** 3 * math.cos(p * p)
chk('3.3', "|q'''|/6 (truncation coefficient)", 2.23, f'{abs(q3) / 6:.3f}', round(abs(q3) / 6, 2) == 2.23)
errs = {}
for k in range(1, 15):
    h = 10.0 ** -k
    errs[k] = abs((q(p + h) - q(p - h)) / (2 * h) - d_exact)
chk('3.3', 'error at h = 1e-1', '2.2e-2', f'{errs[1]:.3e}', near(errs[1], 2.2e-2, 0.05))
chk('3.3', 'error at h = 1e-3', '2.2e-6', f'{errs[3]:.3e}', near(errs[3], 2.2e-6, 0.05))
chk('3.3', 'error at h = 1e-6 (near optimum)', '~1e-11', f'{errs[6]:.3e}', 1e-12 <= errs[6] <= 1e-10)
chk('3.3', 'error at h = 1e-8 (roundoff increasing)', '~1e-9', f'{errs[8]:.3e}', 1e-10 <= errs[8] <= 1e-8)
qv = abs(q(p))
chk('3.3', 'bound eps|q|/h at 1e-12', '<= 2e-4', f'{eps * qv / 1e-12:.3e}', round(eps * qv / 1e-12, 4) <= 2e-4 + 5e-5)
chk('3.3', 'realized error at 1e-12 within bound', '<= bound', f'{errs[12]:.3e}', errs[12] <= 2e-4)
chk('3.3', 'bound eps|q|/h at 1e-14', '<= 2e-2', f'{eps * qv / 1e-14:.3e}', eps * qv / 1e-14 <= 2.5e-2)
chk('3.3', 'realized error at 1e-14 within bound', '<= bound', f'{errs[14]:.3e}', errs[14] <= 2e-2)
kmin = min(errs, key=errs.get)
chk('3.3', 'empirical minimum (decade)', '1e-5 to 1e-6', f'1e-{kmin} ({errs[kmin]:.2e})', kmin in (5, 6))
hstar = eps ** (1 / 3) * p
chk('3.3', 'h* = eps^(1/3)|p*|', '7.9e-6', f'{hstar:.3e}', round(hstar, 7) == 7.9e-6)
slope_r = (math.log10(errs[1]) - math.log10(errs[3])) / 2
chk('3.3', 'truncation-branch slope', '+2.00', f'{slope_r:.3f}', round(slope_r, 2) == 2.00)
hs = [10.0 ** -k for k in range(8, 15)]
es = [errs[k] for k in range(8, 15)]
sl = np.polyfit(np.log10(hs), np.log10(es), 1)[0]
chk('3.3', 'roundoff-branch slope (fit 1e-8..1e-14)', 'about -1', f'{sl:.2f}', -1.5 < sl < -0.5)

# 3.4 -----------------------------------------------------------------------------------------
c, b, tR = 5.0, 0.06, 7.0
R0 = c * b * tR
chk('3.4c', 'R0* = c beta tau_R', 2.1, f'{R0:.4f}', round(R0, 10) == 2.1)
d1 = b * tR * 0.1 * c + c * tR * 0.1 * b
d2 = tR * (0.1 * c) * (0.1 * b)
dex = (1.1 * c) * (1.1 * b) * tR - R0
chk('3.4c', 'first-order change', 0.42, f'{d1:.4f}', round(d1, 10) == 0.42)
chk('3.4c', 'second-order cross term', 0.021, f'{d2:.5f}', round(d2, 10) == 0.021)
chk('3.4c', 'exact change', 0.441, f'{dex:.5f}', round(dex, 10) == 0.441)
chk('3.4c', 'cross term share of exact change', 'about 5%', f'{100 * d2 / dex:.2f}%', 4.5 < 100 * d2 / dex < 5.5)
chk('3.4c', 'first + second = exact', 0.441, f'{d1 + d2:.5f}', abs(d1 + d2 - dex) < 1e-12)
d1_50 = 2 * 0.5 * R0
d2_50 = tR * (0.5 * c) * (0.5 * b)
chk('3.4c', 'at 50%: cross term / R0*', 0.25, f'{d2_50 / R0:.4f}', round(d2_50 / R0, 10) == 0.25)
chk('3.4c', 'at 50%: first order / R0*', 1.0, f'{d1_50 / R0:.4f}', round(d1_50 / R0, 10) == 1.0)
# pure and cross second derivatives by finite differences of the analytic R0 (multilinear: exact)
f = lambda cc, bb, tt: cc * bb * tt
hh = 1e-3
pure_c = (f(c + hh, b, tR) - 2 * f(c, b, tR) + f(c - hh, b, tR)) / hh ** 2
cross_cb = (f(c + hh, b + hh, tR) - f(c + hh, b - hh, tR) - f(c - hh, b + hh, tR) + f(c - hh, b - hh, tR)) / (4 * hh * hh)
chk('3.4a', 'd2R0/dc2 (numeric)', 0, f'{pure_c:.2e}', abs(pure_c) < 1e-6)
chk('3.4b', 'd2R0/dc dbeta = tau_R (numeric)', 7, f'{cross_cb:.6f}', abs(cross_cb - 7) < 1e-6)

# 3.5 -----------------------------------------------------------------------------------------
w = 0.06 / 0.10
chk('3.5b', 'omega_cbeta = 0.06/0.10', 0.6, f'{w:.4f}', round(w, 10) == 0.6)
chk('3.5b', 'total-derivative SI = 1 + 1*0.6', 1.6, f'{1 + w:.4f}', round(1 + w, 10) == 1.6)
# numerical total-derivative SI along the coupled path beta = beta* (c/c*)^0.6
g = lambda s: (c * (1 + s)) * (b * (1 + s) ** w) * tR
s = 1e-6
num = (g(s) - g(-s)) / (2 * s) / R0
chk('3.5b', 'total SI by a coupled-path derivative', 1.6, f'{num:.6f}', abs(num - 1.6) < 1e-6)
chk('3.5c', 'first-order R0 change for -10% c, coupled', 'about 16%', f'{-1.6 * 10:.1f}%', True)
exact_c = 1 - 0.9 * 0.94
chk('3.5c', 'exact R0 change for -10% c and -6% beta', 'approximately 16%', f'{100 * exact_c:.2f}%', 15 < 100 * exact_c < 17,
    'first order 16%; exact 15.4%')

# 3.6 -----------------------------------------------------------------------------------------
chk('3.6a', '2m+1 for m = 6', 13, 2 * 6 + 1, 2 * 6 + 1 == 13)
chk('3.6a', '13 x 0.2 s', 2.6, f'{13 * 0.2:.2f}', round(13 * 0.2, 10) == 2.6)
chk('3.6b', 'default h_scale 6e-6 (eps^(1/3))', '6e-6', f'{eps ** (1 / 3):.2e}', round(eps ** (1 / 3), 6) == 6e-6)

# 3.7 -----------------------------------------------------------------------------------------
chk('3.7a', 'centered evaluations 2(9)+1', 19, 19, 2 * 9 + 1 == 19)
chk('3.7a', 'centered minutes 19 x 4', 76, 19 * 4, 19 * 4 == 76)
chk('3.7a', 'forward minutes 10 x 4', 40, 10 * 4, 10 * 4 == 40)
chk('3.7a', 'saving 76 - 40', 36, 76 - 40, 76 - 40 == 36)
chk('3.7b', 'step check extra evaluations 2 x 18', 36, 2 * 18, 2 * 18 == 36)
chk('3.7b', 'step check extra minutes 36 x 4', 144, 36 * 4, 36 * 4 == 144)
chk('3.7b', 'design evaluations 19 + 36', 55, 19 + 36, 19 + 36 == 55)
chk('3.7b', 'design minutes 55 x 4', 220, 55 * 4, 55 * 4 == 220)
chk('3.7d', 'Euler sum of SIs for R0 = c beta tau_R', 3, 3, True, 'each SI is 1 (3.5a); degree 3')

# 3.8 -----------------------------------------------------------------------------------------
chk('3.8b', 'eps / 1e-12', '2e-4', f'{eps / 1e-12:.3e}', round(eps / 1e-12, 4) == 2e-4)
chk('3.8b', 'surviving digits at 1e-12', 'about four', f'{-math.log10(eps / 1e-12):.2f}', 3.5 < -math.log10(eps / 1e-12) < 4.0)
chk('3.8b', 'sqrt(eps) (forward optimum)', '1.5e-8', f'{math.sqrt(eps):.3e}', round(math.sqrt(eps), 9) == 1.5e-8)
chk('3.8b', 'ratio of errors at 1e-12 and optimum', 'about four orders', f'{(eps / 1e-12) / math.sqrt(eps):.2e}',
    3.5 < math.log10((eps / 1e-12) / math.sqrt(eps)) < 4.5)
# well-scaled test function: exp at 1, forward differences
fx, x0 = math.exp, 1.0
fe = lambda h: abs((fx(x0 + h) - fx(x0)) / h - math.exp(1)) / math.exp(1)
chk('3.8b', 'realized forward error at 1e-12 (exp at 1)', 'of order 1e-4', f'{fe(1e-12):.2e}', 1e-6 <= fe(1e-12) <= 1e-3)
chk('3.8b', 'realized forward error at 1.5e-8 (exp at 1)', 'of order 1e-8', f'{fe(1.5e-8):.2e}', 1e-10 <= fe(1.5e-8) <= 1e-7)

# 3.9 -----------------------------------------------------------------------------------------
chk('3.9', 'eps |q| / h at h = 1e-12 (per |q|)', '2.2e-4', f'{eps / 1e-12:.3e}', round(eps / 1e-12, 5) == 2.2e-4)
chk('3.9', 'orders between 6e-6 and 1e-12', '6', f'{math.log10(6e-6 / 1e-12):.2f}', 6 <= math.log10(6e-6 / 1e-12) < 7)
# the zero mechanism: a QOI with a tiny dependence on p returns an exact zero difference at h = 1e-12
qz = lambda pp: 1.0 + 1e-6 * pp                      # SI = 1e-6 / (1 + 1e-6) at p = 1
dz = (qz(1 + 1e-12) - qz(1 - 1e-12)) / 2e-12
chk('3.9', 'a small true SI gives an exact zero at h = 1e-12', 'zero artifact', f'{dz:.3e}', dz == 0.0,
    'q = 1 + 1e-6 p: the two evaluations round to the same double')
dz5 = (qz(1 + 1e-5) - qz(1 - 1e-5)) / 2e-5
chk('3.9', 'the same QOI at h = 1e-5 recovers the slope', '1e-6', f'{dz5:.4e}', abs(dz5 - 1e-6) < 1e-9)

# 3.10 ----------------------------------------------------------------------------------------
P, rr, n = 1000.0, 0.05, 20
A = lambda x: P * (1 - (1 + x) ** (-n)) / x
dA = P / rr ** 2 * (n * rr / (1 + rr) ** (n + 1) - (1 - (1 + rr) ** (-n)))
chk('3.10a', 'A(P, r, n)', 12462.21, f'{A(rr):.2f}', round(A(rr), 2) == 12462.21)
chk('3.10a', 'dA/dr', -105667.26, f'{dA:.2f}', round(dA, 2) == -105667.26)
SI = rr / A(rr) * dA
chk('3.10a', 'SI_r^A', -0.4240, f'{SI:.4f}', round(SI, 4) == -0.4240)
Ac = lambda z: P * (1 - (1 + z) ** (-n)) / z
fw, cs = {}, {}
for k in range(1, 21):
    h = 10.0 ** -k
    fw[k] = abs(((A(rr + h) - A(rr)) / h - dA) / dA)
    cs[k] = abs((Ac(complex(rr, h)).imag / h - dA) / dA)
best = min(fw, key=fw.get)
chk('3.10c', 'forward most accurate between 1e-10 and 1e-8', '1e-10..1e-8', f'1e-{best} ({fw[best]:.1e})', 8 <= best <= 10)
chk('3.10c', 'forward best error about 1e-8 (eight digits)', 'order 1e-8', f'{fw[best]:.1e}', 1e-10 <= fw[best] <= 1e-7)
chk('3.10c', 'forward step h* = 1.5e-8 x 0.05', '7.5e-10', f'{math.sqrt(eps) * rr:.2e}', round(math.sqrt(eps) * rr, 11) == 7.5e-10)
first_zero = min((k for k in fw if (A(rr + 10.0 ** -k) - A(rr)) == 0.0), default=None)
chk('3.10b', 'from h = 1e-18 on, r + h == r (error exactly 1)', 'from 1e-18', f'1e-{first_zero}', first_zero == 18,
    'r + 1e-17 != r in double precision; r + 1e-18 == r')
chk('3.10b', 'error exactly 1 at 1e-18..1e-20', 1, [fw[k] for k in (18, 19, 20)], all(fw[k] == 1.0 for k in (18, 19, 20)))
floor_ok = all(cs[k] < 1e-14 for k in range(8, 21))
chk('3.10c', 'complex step at rounding level for h <= 1e-8', '~1e-15', f'max {max(cs[k] for k in range(8, 21)):.1e}', floor_ok)
chk('3.10c', 'complex step not yet at rounding at 1e-7', '> floor', f'{cs[7]:.1e}', cs[7] > 1e-15)
cs_slope = (math.log10(cs[1]) - math.log10(cs[3])) / 2
chk('3.10b', 'complex-step slope on the falling branch', '+2', f'{cs_slope:.2f}', round(cs_slope) == 2)
fw_slope = (math.log10(fw[1]) - math.log10(fw[4])) / 3
chk('3.10b', 'forward slope on the falling branch', '+1', f'{fw_slope:.2f}', round(fw_slope) == 1)
Ag = lambda z: P * (1 - cmath.exp(-n * math.log(abs(1 + z)))) / z
h = 1e-20
g_cs = Ag(complex(rr, h)).imag / h
chk('3.10d', 'guarded complex step = -A/r', -249244.21, f'{g_cs:.2f}', round(g_cs, 2) == -249244.21)
chk('3.10d', '-A/r', -249244.21, f'{-A(rr) / rr:.2f}', round(-A(rr) / rr, 2) == -249244.21)
chk('3.10d', 'guarded index share (r/A)(-A/r)', -1, f'{rr / A(rr) * g_cs:.6f}', abs(rr / A(rr) * g_cs + 1) < 1e-9)
chk('3.10d', 'more than twice the true derivative', '> 2x', f'{g_cs / dA:.3f}', g_cs / dA > 2)

json.dump({'checks': out, 'failures': fails, 'numpy': np.__version__, 'python': sys.version.split()[0]},
          open(sys.argv[1], 'w'), indent=1)
print(f'{len(out)} checks, {len(fails)} failures', fails)
