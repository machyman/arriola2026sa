"""ch03_ucurve.py -- the verified visualization for Exercise 3.3 in the Chapter 3 instructor guide.

Centered-difference error for q(p) = sin(p^2) at p* = 1.3, for h = 10^-1, ..., 10^-14, on log-log axes, with
equation (3.9) marked. A correct plot shows three things, and this script measures each one and prints it:
  1. a straight branch of slope 2 for large h (truncation, error about h^2 |q'''(p*)| / 6);
  2. a ragged branch that rises as h falls for small h (rounding, error about C / h);
  3. a minimum between them, near h = 10^-6.
Exit status 1 if any of the three fails, so a regenerated figure that lost a property is caught.

Usage: python3 ch03_ucurve.py [OUT.png]   (default ch03_ucurve.png beside this script)
Needs Python 3, NumPy and Matplotlib. Released under the MIT License, with the rest of this repository.
"""
import math
import os
import sys

import numpy as np

P = 1.3
EPS = np.finfo(float).eps                     # 2.22e-16, double precision


def q(p):
    return math.sin(p * p)


def dq(p):
    return 2.0 * p * math.cos(p * p)        # exact derivative


def d3q(p):
    return -12.0 * p * math.sin(p * p) - 8.0 * p ** 3 * math.cos(p * p)


def errors(p=P):
    """Return the 14 steps and the centered-difference errors at p."""
    hs = np.array([10.0 ** -k for k in range(1, 15)])
    err = np.array([abs((q(p + h) - q(p - h)) / (2.0 * h) - dq(p)) for h in hs])
    return hs, err


def properties(hs, err):
    """Measure the three properties a correct plot must show."""
    right = hs >= 1e-4                                  # truncation branch: 1e-1 .. 1e-4
    left = hs <= 1e-9                                   # rounding branch:   1e-9 .. 1e-14
    slope_right = np.polyfit(np.log10(hs[right]), np.log10(err[right]), 1)[0]
    slope_left = np.polyfit(np.log10(hs[left]), np.log10(err[left]), 1)[0]
    k = int(np.argmin(err))
    return {'slope_right': float(slope_right), 'slope_left': float(slope_left),
            'h_min': float(hs[k]), 'err_min': float(err[k]),
            'h_eq_3_9': float(EPS ** (1 / 3) * abs(P)), 'c_right': abs(d3q(P)) / 6.0}


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                              'ch03_ucurve.png')
    hs, err = errors()
    pr = properties(hs, err)
    print(f"right-branch slope {pr['slope_right']:.3f}   (a correct plot: 2)")
    print(f"left-branch slope  {pr['slope_left']:.2f}    (a correct plot: about -1, ragged)")
    print(f"minimum at h = {pr['h_min']:.0e}, error {pr['err_min']:.2e}   (a correct plot: near 1e-6)")
    print(f"equation (3.9): h* = {pr['h_eq_3_9']:.2e}")
    good = (abs(pr['slope_right'] - 2) < 0.05 and pr['slope_left'] < -0.5 and 1e-7 <= pr['h_min'] <= 1e-5)

    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    ax.loglog(hs, err, 'o-', color='#1f4e79', label='centered difference')
    ax.loglog(hs, pr['c_right'] * hs ** 2, '--', color='#999999', label=r"$h^2|q'''(p^*)|/6$ (slope 2)")
    ax.axvline(pr['h_eq_3_9'], color='#b03a2e', lw=1, label='equation (3.9)')
    ax.set_xlabel('step $h$')
    ax.set_ylabel('absolute error')
    ax.set_title(r'Exercise 3.3: $q(p)=\sin(p^2)$ at $p^*=1.3$')
    ax.set_ylim(1e-12, 1e0)
    ax.legend(loc='upper center', fontsize=9)
    ax.grid(True, which='major', alpha=0.3)
    fig.tight_layout()
    fig.savefig(out, dpi=150, metadata={'Software': None})
    print('wrote', out)
    return 0 if good else 1


if __name__ == '__main__':
    sys.exit(main())
