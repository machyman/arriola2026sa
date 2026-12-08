---
title: "MATLAB: Forward sensitivity"
permalink: /software/matlab/fse/
---

# MATLAB library: `software/matlab/fse`

The augmented forward sensitivity system, its Jacobian, time-dependent indices. Click a file name to read it on GitHub; each opens with its help text.

| File | What it does |
|---|---|
| [`compute_time_si.m`](https://github.com/machyman/arriola2026sa/blob/main/software/matlab/fse/compute_time_si.m) | Time-dependent sensitivity indices for the SIR model. |
| [`plot_time_si.m`](https://github.com/machyman/arriola2026sa/blob/main/software/matlab/fse/plot_time_si.m) | Publication figure: time-dependent SI curves alongside I(t). |
| [`sir_augmented.m`](https://github.com/machyman/arriola2026sa/blob/main/software/matlab/fse/sir_augmented.m) | Augmented ODE: SIR model + 12 forward sensitivity equations. |
| [`sir_jacobian.m`](https://github.com/machyman/arriola2026sa/blob/main/software/matlab/fse/sir_jacobian.m) | Jacobian of the SIR right-hand side at a given state. |

To use the library, add `software/matlab` and its subfolders to the MATLAB path, or download the repository from
[GitHub](https://github.com/machyman/arriola2026sa). Back to [Software](../../).
