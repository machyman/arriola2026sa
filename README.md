# Companion materials for *Foundations of Sensitivity Analysis*

Companion code for ***Foundations of Sensitivity Analysis: From Local to Global
Sensitivity*** by Leon M. Arriola and James M. Hyman. In preparation for submission to the SIAM
*Computational Science and Engineering* series. The book has not been submitted, is not under
review, and has not been accepted for publication.

The notebooks and the MATLAB library match manuscript version v1_33_0. The drafts in `docs/` are v1_28_0.

---

## What is here

**Nine Python notebooks**, one per chapter. Each recomputes examples from its chapter and asserts
selected results against fresh computation rather than merely printing them. Each runs end to end in
Google Colab with no local installation and no data files. Click a badge to open one directly.

| Chapter | Notebook | Run it |
|---|---|---|
| 1. Introduction and Overview | [`ch01_intro.ipynb`](software/python/ch01_intro.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch01_intro.ipynb) |
| 2. Measuring Local Sensitivity | [`ch02_local_sa.ipynb`](software/python/ch02_local_sa.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch02_local_sa.ipynb) |
| 3. Computing Sensitivity in Practice | [`ch03_computing.ipynb`](software/python/ch03_computing.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch03_computing.ipynb) |
| 4. Analytic Forward Sensitivity Analysis | [`ch04_analytic_forward_sensitivity_analysis.ipynb`](software/python/ch04_analytic_forward_sensitivity_analysis.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch04_analytic_forward_sensitivity_analysis.ipynb) |
| 5. The Adjoint in Linear Algebra | [`ch05_the_adjoint_in_linear_algebra.ipynb`](software/python/ch05_the_adjoint_in_linear_algebra.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch05_the_adjoint_in_linear_algebra.ipynb) |
| 6. The Adjoint for Dynamical Systems | [`ch06_adjoint_odes.ipynb`](software/python/ch06_adjoint_odes.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch06_adjoint_odes.ipynb) |
| 7. Adjoint Sensitivity in Practice | [`ch07_adjoint_practice.ipynb`](software/python/ch07_adjoint_practice.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch07_adjoint_practice.ipynb) |
| 8. Caveat Emptor, Limitations of Local Sensitivity Analysis | [`ch08_caveat_emptor.ipynb`](software/python/ch08_caveat_emptor.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch08_caveat_emptor.ipynb) |
| 9. Global Sensitivity Analysis and Sobol Indices | [`ch09_global_sa.ipynb`](software/python/ch09_global_sa.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/machyman/arriola2026sa/blob/main/software/python/ch09_global_sa.ipynb) |

**The MATLAB reference library**, eighteen functions across four modules, with an automated test
suite. Each function corresponds directly to a concept or algorithm in the text.

| Module | Contents |
|---|---|
| [`software/matlab/core`](https://github.com/machyman/arriola2026sa/tree/main/software/matlab/core) | the sensitivity index, the Jacobian, the SIR model and its nominal parameters, tornado plots |
| [`software/matlab/fse`](https://github.com/machyman/arriola2026sa/tree/main/software/matlab/fse) | the augmented forward sensitivity system, its Jacobian, time-dependent indices |
| [`software/matlab/adjoint`](https://github.com/machyman/arriola2026sa/tree/main/software/matlab/adjoint) | the SIR adjoint right-hand side and the adjoint solve |
| [`software/matlab/globalsa`](https://github.com/machyman/arriola2026sa/tree/main/software/matlab/globalsa) | LHS, PRCC, Saltelli sampling, the Jansen estimator, Morris screening |

Automated tests are in [`software/matlab/tests`](https://github.com/machyman/arriola2026sa/tree/main/software/matlab/tests). Changes are recorded in
[`CHANGELOG.md`](CHANGELOG.md).

**A draft of the book**,
[`docs/sensitivity_analysis_book_v1_28_0.pdf`](docs/sensitivity_analysis_book_v1_28_0.pdf). It is a
preliminary version, not yet edited by SIAM. The version is in the filename, on the title page and
in the footer of every page, so review comments can cite it unambiguously.

**A draft of the solutions manual**,
[`docs/solutions_manual_v1_28_0.pdf`](docs/solutions_manual_v1_28_0.pdf), with a worked solution to every
exercise. It is written for self-study as much as for use as an instructor's key, and it carries the same
version as the book draft.

**Open solutions to Chapter 3**, [`docs/ch03_open_solutions.md`](docs/ch03_open_solutions.md), in Markdown,
with every number checked against fresh computation or the book's text. The recomputations are in
[`docs/checks/verify_ch03.py`](docs/checks/verify_ch03.py). Open solutions for the other chapters, a student
guide and a teacher's guide will follow.

Everything here is public by design, solutions included. The teacher's guide is written on the assumption
that students may read every solution in it. It earns its place by helping a teacher decide what to ask
next: what students should understand, what to ask before they calculate, what a plausible wrong answer
reveals, and a follow-up that shows whether their understanding has changed.

---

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

---

## Citation

GitHub renders a **Cite this repository** button from `CITATION.cff`, in the sidebar on the
repository home page. It offers APA and BibTeX and stays in step with the version recorded there.

To cite a specific draft, give its version. It appears in the filename, on the title page and in the
footer of every page:

> Arriola, L. M. and Hyman, J. M. (2026). *Foundations of Sensitivity Analysis: From Local
> to Global Sensitivity*, v1_28_0. Manuscript in preparation.
> https://github.com/machyman/arriola2026sa

```bibtex
@unpublished{arriola2026foundations,
  author = {Arriola, Leon M. and Hyman, James M.},
  title  = {Foundations of Sensitivity Analysis: From Local to Global
            Sensitivity},
  note   = {Manuscript in preparation for submission to SIAM
            (Computational Science and Engineering series). Not submitted,
            not under review, not accepted. Details subject to change.},
  year   = {2026}
}
```

## Use of AI tools

Generative AI tools were used in preparing the book and these materials, including in writing and
testing the companion code and in checking numerical results against independent computation. The
book's Preface carries the full declaration and the verification that assistance was subject to.

## License

The code, the solutions and the guides in this repository are released under the MIT License (see
[`LICENSE`](LICENSE)). The book's text is released under the same license from manuscript version v1_33_0 on,
as that version's copyright page states; the v1_28_0 drafts posted here predate the change. The book is in
preparation for submission to SIAM and no publishing agreement is in place.

---

*Leon Arriola died before this book was finished. The work is his as much as anyone's.*
