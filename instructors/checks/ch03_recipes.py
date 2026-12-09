"""ch03_recipes.py -- make and test instances of the variant recipes in the Chapter 3 instructor guide.

Each recipe draws an instance, says whether an instance is valid (the guide's "what invalidates" rule), and
computes the answer a student should reach. No model is needed to make an instance.

  python3 ch03_recipes.py make RECIPE SEED     print one valid instance and its answer (keep the seed private)
  python3 ch03_recipes.py selftest [SEED]      for every recipe: three random valid instances must pass the rule
                                               and behave as the guide says; one invalid instance must be rejected
                                               and show why. Exit status 1 on any failure.

Recipes: ex3.2 ex3.3 ex3.4 ex3.5 ex3.7 ex3.8 oralA oralB oralC.
Needs Python 3 and NumPy. Released under the MIT License, with the rest of this repository.
"""
import json
import math
import random
import sys

import numpy as np

EPS64 = float(np.finfo(np.float64).eps)
EPS32 = float(np.finfo(np.float32).eps)


# ------------------------------------------------------------------ test functions for the step-size recipes
def family(name, a):
    """Return q, q', q'', q''' for one of two smooth families with parameter a."""
    if name == 'sin':                                   # q = sin(a p^2)
        return (lambda p: math.sin(a * p * p),
                lambda p: 2 * a * p * math.cos(a * p * p),
                lambda p: 2 * a * math.cos(a * p * p) - 4 * a * a * p * p * math.sin(a * p * p),
                lambda p: -12 * a * a * p * math.sin(a * p * p) - 8 * a ** 3 * p ** 3 * math.cos(a * p * p))
    if name == 'gauss':                                 # q = exp(-a p^2)
        e = lambda p: math.exp(-a * p * p)
        return (e,
                lambda p: -2 * a * p * e(p),
                lambda p: (4 * a * a * p * p - 2 * a) * e(p),
                lambda p: (12 * a * a * p - 8 * a ** 3 * p ** 3) * e(p))
    raise ValueError(name)


def fd_errors(name, a, p, method='centered', precision='double', ks=None):
    """Finite-difference errors at p for h = 10^-k; returns {h: error}."""
    q, dq, _, _ = family(name, a)
    ks = ks if ks is not None else [x / 4 for x in range(4, 57)]           # h = 10^-1 .. 10^-14, quarter decades
    out = {}
    for k in ks:
        h = 10.0 ** -k
        if precision == 'single':
            f = lambda x: float(np.float32(q(float(np.float32(x)))))
            P, H = float(np.float32(p)), float(np.float32(h))
            if method == 'centered':
                d = float((np.float32(f(P + H)) - np.float32(f(P - H))) / np.float32(2 * H))
            else:
                d = float((np.float32(f(P + H)) - np.float32(f(P))) / np.float32(H))
        else:
            d = (q(p + h) - q(p - h)) / (2 * h) if method == 'centered' else (q(p + h) - q(p)) / h
        out[h] = abs(d - dq(p))
    return out


def slope(errs, hmax, hmin):
    hs = [h for h in errs if hmin <= h <= hmax and errs[h] > 0]
    return float(np.polyfit(np.log10(hs), np.log10([errs[h] for h in hs]), 1)[0])


def argmin_h(errs):
    return min(errs, key=errs.get)


# ------------------------------------------------------------------ recipes
def ex32_draw(rng):
    m = rng.randint(8, 40)
    return {'m': m, 'r': rng.randint(2, m // 3), 't_s': rng.choice([10, 20, 30, 45, 60])}


def ex32_valid(x):
    if not (8 <= x['m'] <= 40 and 10 <= x['t_s'] <= 60):
        return False, 'outside the recipe ranges'
    if x['r'] >= x['m']:
        return False, 'r >= m: the adjoint is no longer cheaper than a forward difference'
    return True, ''


def ex32_answer(x):
    m, r, t = x['m'], x['r'], x['t_s']
    runs = {'forward': m + 1, 'centered': 2 * m + 1, 'fourth order': 4 * m + 1, 'complex step': m,
            'forward sensitivity': m + 1, 'adjoint': r + 1}
    budget = 3 * 3600 // t
    return {'runs': runs, 'centered seconds': (2 * m + 1) * t,
            'largest m in 3 h': {'forward': budget - 1, 'centered': (budget - 1) // 2}}


def ex32_behaves(x):
    a = ex32_answer(x)['runs']
    return a['adjoint'] < a['forward'] < a['centered'], 'adjoint < forward < centered'


def ex33_draw(rng):
    while True:
        x = {'family': rng.choice(['sin', 'gauss']), 'a': round(rng.uniform(0.5, 1.5), 2),
             'p': round(rng.uniform(1.0, 1.8), 2)}
        if ex33_valid(x)[0]:
            return x


def ex33_valid(x):
    q, _, _, d3 = family(x['family'], x['a'])
    if abs(q(x['p'])) < 0.2:
        return False, 'q is near zero: reserved for the next turn'
    if abs(d3(x['p'])) < 0.5:
        return False, "q''' is near zero: the right branch's slope changes from 2 to 4"
    if abs(math.log10(balance_step(x, 'centered', EPS64) / (EPS64 ** (1 / 3) * max(abs(x['p']), 1.0)))) > 0.5:
        return False, "q does not vary on the scale of p*, as (3.9) assumes (|q'''| about |q|/|p*|^3)"
    return True, ''


def balance_step(x, method, eps):
    """The step that balances truncation, (h/2)|q''| or (h^2/6)|q'''|, against rounding eps*|q|/h, as in Section
    3.3 of the book. Equations (3.8) and (3.9) replace the length scale this sets with |p*|, which assumes that q
    varies on the scale of p*: |q''| about |q|/|p*|^2 and |q'''| about |q|/|p*|^3. A recipe accepts an instance when
    this step and the printed rule agree within half a decade."""
    q, _, d2, d3 = family(x['family'], x['a'])
    p = x['p']
    if method == 'forward':
        return math.sqrt(2 * eps * abs(q(p)) / abs(d2(p)))
    return (3 * eps * abs(q(p)) / abs(d3(p))) ** (1 / 3)


def ex33_answer(x):
    e = fd_errors(x['family'], x['a'], x['p'], ks=list(range(1, 15)))     # the exercise's grid: 10^-1 .. 10^-14
    return {'best h (decade grid)': argmin_h(e), 'eq 3.9 h*': EPS64 ** (1 / 3) * max(abs(x['p']), 1.0)}


def fitted_step(errs, method, hstar, hfloor):
    """Fit the truncation branch (c h^k, k = 1 forward or 2 centered) above hstar and the rounding branch C/h
    below hstar/1000, then return the step that balances them. Robust where the raw minimum is ragged."""
    k = 1 if method == 'forward' else 2
    right = [h for h in errs if 10 * hstar <= h <= 100 * hstar and errs[h] > 0]
    left = [h for h in errs if hfloor <= h <= hstar / 1000 and errs[h] > 0]
    c = math.exp(np.mean([math.log(errs[h] / h ** k) for h in right]))
    C = math.exp(np.mean([math.log(errs[h] * h) for h in left]))
    return (C / (k * c)) ** (1 / (k + 1))


def ex33_behaves(x):
    e = fd_errors(x['family'], x['a'], x['p'])
    s = slope(e, 10 ** -1, 10 ** -2.5)
    h39 = ex33_answer(x)['eq 3.9 h*']
    dec = abs(math.log10(fitted_step(e, 'centered', h39, 1e-14) / h39))
    return abs(s - 2) < 0.2 and dec <= 1.0, f'right slope {s:.2f}, fitted balance {dec:.2f} decades from (3.9)'


def ex34_draw(rng):
    pair = rng.sample(['c', 'beta', 'tauR'], 2)
    d = [round(rng.choice([-1, 1]) * rng.uniform(0.05, 0.30), 2) for _ in range(2)]
    return {'nominal': {'c': round(rng.uniform(2, 10), 1), 'beta': round(rng.uniform(0.02, 0.1), 3),
                        'tauR': round(rng.uniform(4, 14), 1)},
            'moved': {pair[0]: d[0], pair[1]: d[1]}, 'exponents': {'c': 1, 'beta': 1, 'tauR': 1}}


def ex34_valid(x):
    if any(x['exponents'][k] != 1 for k in x['moved']):
        return False, 'a moved parameter has an exponent other than 1: its pure second derivative is not zero'
    if any(not 0.05 <= abs(v) <= 0.30 for v in x['moved'].values()):
        return False, 'a change outside 5% to 30%'
    return True, ''


def _R0(x, scale):
    return math.prod((x['nominal'][k] * scale.get(k, 1.0)) ** x['exponents'][k] for k in x['nominal'])


def ex34_answer(x):
    R0 = _R0(x, {})
    (k1, d1), (k2, d2) = x['moved'].items()
    first = R0 * (x['exponents'][k1] * d1 + x['exponents'][k2] * d2)       # sum of partial * change
    cross = R0 * x['exponents'][k1] * x['exponents'][k2] * d1 * d2
    pure = 0.5 * R0 * sum(x['exponents'][k] * (x['exponents'][k] - 1) * d * d for k, d in x['moved'].items())
    exact = _R0(x, {k1: 1 + d1, k2: 1 + d2}) - R0
    return {'R0': R0, 'first order': first, 'second-order terms': cross + pure, 'exact': exact}


def ex34_behaves(x):
    a = ex34_answer(x)
    gap = abs(a['first order'] + a['second-order terms'] - a['exact'])
    return gap <= 1e-12 * max(1.0, abs(a['R0'])), f'second-order sum misses the exact change by {gap:.1e}'


def ex35_draw(rng):
    xpct = rng.choice([5, 10, 20])
    w = round(rng.choice([-1, 1]) * rng.uniform(0.2, 1.0), 1)
    return {'x_pct_c': xpct, 'y_pct_beta': round(w * xpct, 1), 'a': rng.choice([0.5, 1, 2]),
            'b': rng.choice([0.5, 1, 2])}


def ex35_valid(x):
    if x['x_pct_c'] == 0:
        return False, 'no change in c'
    if x['y_pct_beta'] == 0:
        return False, 'y = 0: the standard and total-derivative indices agree'
    return True, ''


def ex35_answer(x):
    w = x['y_pct_beta'] / x['x_pct_c']
    return {'standard SI (c)': x['a'], 'omega': w, 'total-derivative SI': x['a'] + x['b'] * w}


def ex35_behaves(x):
    w, a, b = ex35_answer(x)['omega'], x['a'], x['b']
    R0 = lambda c: c ** a * (0.06 * c ** w) ** b * 7.0          # beta moves with c at the stated rate
    h = 1e-6
    num = (math.log(R0(math.exp(h))) - math.log(R0(math.exp(-h)))) / (2 * h)
    tot = ex35_answer(x)['total-derivative SI']
    return abs(num - tot) < 1e-6, f'log-log slope along the coupling {num:.6f} vs a + b*omega {tot:.6f}'


def ex37_draw(rng):
    while True:
        x = {'m': rng.randint(4, 20), 'r': rng.randint(1, 5), 't_min': rng.randint(1, 15)}
        if ex37_valid(x)[0]:
            return x


def ex37_valid(x):
    if (2 * x['m'] + 1) * x['t_min'] > 480:
        return False, 'one centered Jacobian takes more than an eight-hour day'
    return True, ''


def ex37_answer(x):
    m, t = x['m'], x['t_min']
    return {'centered runs': 2 * m + 1, 'centered minutes': (2 * m + 1) * t, 'forward minutes': (m + 1) * t,
            'runs with the step check': 6 * m + 1, 'minutes with the step check': (6 * m + 1) * t}


def ex37_behaves(x):
    a = ex37_answer(x)
    return a['runs with the step check'] == a['centered runs'] + 4 * x['m'], '1 + 2m + 2m + 2m runs'


def ex38_draw(rng):
    return {'h': 10.0 ** -rng.randint(10, 13), 'method': rng.choice(['forward', 'centered'])}


def best_step(method):
    return math.sqrt(EPS64) if method == 'forward' else EPS64 ** (1 / 3)


def ex38_valid(x):
    if x['h'] >= best_step(x['method']):
        return False, "the step is at or above the method's best step: no rounding problem to find"
    return True, ''


def ex38_answer(x):
    rel = abs(_fd_exp(x['h'], x['method']) - math.e) / math.e
    return {'rounding estimate eps/h': EPS64 / x['h'], 'measured relative error (exp at 1)': rel,
            'digits': -math.log10(rel)}


def _fd_exp(h, method):
    f = math.exp
    return (f(1 + h) - f(1 - h)) / (2 * h) if method == 'centered' else (f(1 + h) - f(1)) / h


def ex38_behaves(x):
    a = ex38_answer(x)
    opt = abs(_fd_exp(best_step(x['method']), x['method']) - math.e) / math.e
    ratio = a['measured relative error (exp at 1)'] / a['rounding estimate eps/h']
    return 1e-2 < ratio < 30 and a['measured relative error (exp at 1)'] > 10 * opt, \
        f'measured / (eps/h) = {ratio:.2f}; {a["measured relative error (exp at 1)"] / opt:.0f}x the best-step error'


def oralA_draw(rng):
    while True:
        x = {'family': rng.choice(['sin', 'gauss']), 'a': round(rng.uniform(0.5, 1.5), 2),
             'p': round(rng.uniform(1.0, 1.8), 2), 'precision': rng.choice(['double', 'single']),
             'method': rng.choice(['forward', 'centered'])}
        if oralA_valid(x)[0]:
            return x


def oralA_valid(x):
    _, _, d2, d3 = family(x['family'], x['a'])
    t = d2(x['p']) if x['method'] == 'forward' else d3(x['p'])
    if abs(t) < 0.5:
        return False, 'the truncation term vanishes at this point'
    eps = EPS64 if x['precision'] == 'double' else EPS32
    if abs(math.log10(balance_step(x, x['method'], eps) / oralA_answer(x)['formula step'])) > 0.5:
        return False, ("q does not vary on the scale of p*, as (3.8) and (3.9) assume "
                       "(|q''| about |q|/|p*|^2, |q'''| about |q|/|p*|^3)")
    return True, ''


def oralA_answer(x):
    eps = EPS64 if x['precision'] == 'double' else EPS32
    k = 0.5 if x['method'] == 'forward' else 1 / 3
    return {'formula step': eps ** k * max(abs(x['p']), 1.0)}


def oralA_behaves(x):
    e = fd_errors(x['family'], x['a'], x['p'], x['method'], x['precision'],
                  ks=[k / 4 for k in range(4, 29 if x['precision'] == 'single' else 57)])
    hf = oralA_answer(x)['formula step']
    dec = abs(math.log10(fitted_step(e, x['method'], hf, 1e-7 if x['precision'] == 'single' else 1e-14) / hf))
    return dec <= 1.0, f'fitted balance {dec:.2f} decades from the formula step'


def oralC_draw(rng):
    x = ex38_draw(rng)
    x['correlation_note'] = rng.choice([True, False])
    return x


def oralC_valid(x):
    if ex38_valid(x)[0] or x.get('correlation_note'):
        return True, ''
    return False, 'a table at or near the best step with no correlation note: nothing to find'


RECIPES = {
    'ex3.2': (ex32_draw, ex32_valid, ex32_answer, ex32_behaves, {'m': 10, 'r': 12, 't_s': 30}),
    'ex3.3': (ex33_draw, ex33_valid, ex33_answer, ex33_behaves, {'family': 'sin', 'a': 1.0, 'p': 1.474661326776}),
    'ex3.4': (ex34_draw, ex34_valid, ex34_answer, ex34_behaves,
              {'nominal': {'c': 5.0, 'beta': 0.06, 'tauR': 7.0}, 'moved': {'c': 0.1, 'beta': 0.1},
               'exponents': {'c': 2, 'beta': 1, 'tauR': 1}}),
    'ex3.5': (ex35_draw, ex35_valid, ex35_answer, ex35_behaves, {'x_pct_c': 10, 'y_pct_beta': 0.0, 'a': 1, 'b': 1}),
    'ex3.7': (ex37_draw, ex37_valid, ex37_answer, ex37_behaves, {'m': 18, 'r': 3, 't_min': 14}),
    'ex3.8': (ex38_draw, ex38_valid, ex38_answer, ex38_behaves, {'h': 1e-5, 'method': 'centered'}),
    'oralA': (oralA_draw, oralA_valid, oralA_answer, oralA_behaves,
              {'family': 'sin', 'a': 1.0, 'p': 1.474661326776, 'precision': 'double', 'method': 'centered'}),
    'oralB': (ex32_draw, ex32_valid, ex32_answer, ex32_behaves, {'m': 9, 'r': 9, 't_s': 30}),
    'oralC': (oralC_draw, oralC_valid, ex38_answer, ex38_behaves,
              {'h': 1e-5, 'method': 'centered', 'correlation_note': False}),
}


def why_invalid(name, x):
    """For the invalid control, show the behaviour the rule protects."""
    if name == 'ex3.3' or name == 'oralA':
        e = fd_errors(x['family'], x['a'], x['p'])
        return f'right-branch slope {slope(e, 10 ** -1, 10 ** -2.5):.2f} (2 for a valid instance)'
    if name == 'ex3.4':
        a = ex34_answer(x)
        gap = abs(a['first order'] + a['second-order terms'] - a['exact'])
        return f'second-order sum misses the exact change by {gap:.4f} (0 for a valid instance)'
    return ''


def selftest(seed):
    rng = random.Random(seed)
    fails, report = 0, []
    for name, (draw, valid, answer, behaves, bad) in RECIPES.items():
        for i in range(3):
            x = draw(rng)
            ok_v, why = valid(x)
            ok_b, note = behaves(x)
            ok = ok_v and ok_b
            fails += not ok
            report.append({'recipe': name, 'kind': 'valid', 'instance': x, 'ok': ok, 'note': note or why})
            print(f"{'OK  ' if ok else 'FAIL'} {name:6} valid   {json.dumps(x)[:90]:90} {note}")
        ok_v, why = valid(bad)
        ok = not ok_v
        fails += not ok
        extra = why_invalid(name, bad)
        report.append({'recipe': name, 'kind': 'invalid', 'instance': bad, 'ok': ok, 'note': why, 'shows': extra})
        print(f"{'OK  ' if ok else 'FAIL'} {name:6} invalid {json.dumps(bad)[:90]:90} rejected: {why} {extra}")
    print(f'{len(report)} instances, {fails} failures')
    return fails, report


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == 'selftest':
        fails, _ = selftest(int(sys.argv[2]) if len(sys.argv) > 2 else 2026)
        return 1 if fails else 0
    if len(sys.argv) == 4 and sys.argv[1] == 'make' and sys.argv[2] in RECIPES:
        draw, valid, answer, _, _ = RECIPES[sys.argv[2]]
        x = draw(random.Random(int(sys.argv[3])))
        print(json.dumps({'instance': x, 'answer': answer(x)}, indent=1, default=float))
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main())
