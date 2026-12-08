---
title: "MATLAB: Global SA"
permalink: /software/matlab/globalsa/
---

# MATLAB library: `software/matlab/globalsa`

Scrambled Sobol' sampling (the book's default sampler), Latin hypercube sampling, PRCC, Saltelli sampling, the Jansen estimator, Morris screening. Click a file name to read it on GitHub; each opens with its help text.

| File | What it does |
|---|---|
| [`compute_prcc.m`](https://github.com/machyman/arriola2026sa/blob/main/software/matlab/globalsa/compute_prcc.m) | Partial Rank Correlation Coefficients (PRCC). |
| [`lhs_sample.m`](https://github.com/machyman/arriola2026sa/blob/main/software/matlab/globalsa/lhs_sample.m) | Latin hypercube sample in a rectangular parameter domain; the alternative that Section 9.2.3 compares. |
| [`morris_screening.m`](https://github.com/machyman/arriola2026sa/blob/main/software/matlab/globalsa/morris_screening.m) | Morris screening via elementary effects. |
| [`run_global_sa_sir.m`](https://github.com/machyman/arriola2026sa/blob/main/software/matlab/globalsa/run_global_sa_sir.m) | Complete global SA pipeline for the SIR model. |
| [`saltelli_sample.m`](https://github.com/machyman/arriola2026sa/blob/main/software/matlab/globalsa/saltelli_sample.m) | Generate A and B sample matrices for Sobol analysis. |
| [`sobol_sample.m`](https://github.com/machyman/arriola2026sa/blob/main/software/matlab/globalsa/sobol_sample.m) | Scrambled Sobol' sample in a rectangular parameter domain; the default sampler. |
| [`sobol_jansen.m`](https://github.com/machyman/arriola2026sa/blob/main/software/matlab/globalsa/sobol_jansen.m) | Sobol first-order and total-order indices via Jansen estimators. |

To use the library, add `software/matlab` and its subfolders to the MATLAB path, or download the repository from
[GitHub](https://github.com/machyman/arriola2026sa). Back to [Software](../../).
