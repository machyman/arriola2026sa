---
title: Software
permalink: /software/
---

# Software

Two implementations accompany the book. The Python notebooks are the primary one: the book's computations are done
and checked in Python. The MATLAB library is a parallel reference implementation.

## Python notebooks

Nine notebooks, one per chapter. Each recomputes examples from its chapter and asserts selected results against
fresh computation rather than merely printing them. Each runs end to end in Google Colab with no local installation
and no data files. Click a badge to open one directly.

| Chapter | Notebook | Run it |
|---|---|---|
| 1. Introduction and Overview | [`ch01_intro.ipynb`](https://github.com/machyman/arriola2026sa/blob/main/software/python/ch01_intro.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch01_intro.ipynb) |
| 2. Measuring Local Sensitivity | [`ch02_local_sa.ipynb`](https://github.com/machyman/arriola2026sa/blob/main/software/python/ch02_local_sa.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch02_local_sa.ipynb) |
| 3. Computing Sensitivity in Practice | [`ch03_computing.ipynb`](https://github.com/machyman/arriola2026sa/blob/main/software/python/ch03_computing.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch03_computing.ipynb) |
| 4. Analytic Forward Sensitivity Analysis | [`ch04_analytic_forward_sensitivity_analysis.ipynb`](https://github.com/machyman/arriola2026sa/blob/main/software/python/ch04_analytic_forward_sensitivity_analysis.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch04_analytic_forward_sensitivity_analysis.ipynb) |
| 5. The Adjoint in Linear Algebra | [`ch05_the_adjoint_in_linear_algebra.ipynb`](https://github.com/machyman/arriola2026sa/blob/main/software/python/ch05_the_adjoint_in_linear_algebra.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch05_the_adjoint_in_linear_algebra.ipynb) |
| 6. The Adjoint for Dynamical Systems | [`ch06_adjoint_odes.ipynb`](https://github.com/machyman/arriola2026sa/blob/main/software/python/ch06_adjoint_odes.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch06_adjoint_odes.ipynb) |
| 7. Adjoint Sensitivity in Practice | [`ch07_adjoint_practice.ipynb`](https://github.com/machyman/arriola2026sa/blob/main/software/python/ch07_adjoint_practice.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch07_adjoint_practice.ipynb) |
| 8. Caveat Emptor, Limitations of Local Sensitivity Analysis | [`ch08_caveat_emptor.ipynb`](https://github.com/machyman/arriola2026sa/blob/main/software/python/ch08_caveat_emptor.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch08_caveat_emptor.ipynb) |
| 9. Global Sensitivity Analysis and Sobol Indices | [`ch09_global_sa.ipynb`](https://github.com/machyman/arriola2026sa/blob/main/software/python/ch09_global_sa.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch09_global_sa.ipynb) |

## MATLAB reference library

Nineteen functions across four modules, with an automated test suite. Each function corresponds directly to a
concept or algorithm in the text.

| Module | Contents |
|---|---|
| [`software/matlab/core`](matlab/core/) | the sensitivity index, the Jacobian, the SIR model and its nominal parameters, tornado plots |
| [`software/matlab/fse`](matlab/fse/) | the augmented forward sensitivity system, its Jacobian, time-dependent indices |
| [`software/matlab/adjoint`](matlab/adjoint/) | the SIR adjoint right-hand side and the adjoint solve |
| [`software/matlab/globalsa`](matlab/globalsa/) | Scrambled Sobol' sampling (the default), Latin hypercube sampling, PRCC, Saltelli sampling, the Jansen estimator, Morris screening |
| [`software/matlab/tests`](matlab/tests/) | the automated test suites for the four modules |

## Running the notebooks

Click any **Open in Colab** badge above. Nothing is installed locally and no account setup is
needed beyond a Google login.

Run the cells **in order**. Several notebooks build state across cells. For example,
`ch06_adjoint_odes.ipynb` computes the forward solve, the backward adjoint solve, and the
sensitivity integrals in successive cells, and the later verification and figure cells depend on
those results.

Dependencies are `numpy`, `scipy`, and `matplotlib`, all preinstalled in Colab.

## What the checks cover

Each notebook ends with assertions rather than printed output alone. Some check structural
identities that hold independently of solver tolerances. In `ch06`, for instance, the normalized
indices for the contact rate `c` and the transmission probability `β` must be equal, since the two
enter the model only through the product `cβ`. Others check numbers the book prints, at the
precision it prints them.

A notebook that runs to completion has passed its own assertions. That does not mean every number
quoted in its chapter has been checked; the assertions cover selected results.

## Reproducing the Chapter 6 sensitivity table

`ch06_adjoint_odes.ipynb` defines `run_sir_adjoint(p)`, which returns the raw derivatives
`dJ/dp_j` and the normalized sensitivity indices for the burden functional `J = ∫₀⁹⁰ I dt`. This
is the function cited in the solutions manual for Exercise 6.3:

```python
r = run_sir_adjoint(sir_nominal())
# J = 5679.0170
#      c:  raw dJ/dp =    +848.1303    SI = +0.746723
#   beta:  raw dJ/dp =  +70677.5272    SI = +0.746723
#  tau_R:  raw dJ/dp =   +1322.5504    SI = +1.630186
#  tau_m:  raw dJ/dp =      -0.0004    SI = -0.000789
```

Two structural checks hold: `dJ/dβ ÷ dJ/dc = c/β = 83.333` exactly, and `S_c = S_β` to six
significant figures.
