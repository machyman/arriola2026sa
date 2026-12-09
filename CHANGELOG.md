# Changelog

Changes to the companion materials in this repository: the Python notebooks, the
MATLAB library, and drafts of the book and its solutions manual in `docs/`.

Versions match the manuscript, so a change here can be traced to the draft it
accompanies. The full development history of the book itself is not recorded
here; earlier revisions of this file tracked manuscript sessions rather than
changes to these materials, and are preserved in the repository's Git history.

---

## Chapter 3 instructor guide, revised (2026-12-08)

- **Changed:** `instructors/ch03_instructor_guide.md`. The step-size recipes (Exercise 3.3 and oral-defense recipe A) now state the assumption behind equations (3.8) and (3.9), as Section 3.3 of the book gives it: the output varies on the scale of the parameter, $`|q'''| \approx |q|/|p^*|^3`$. The rubric example names the criterion "What it showed".
- **Changed:** `instructors/checks/ch03_recipes.py`. The forward-difference balance now follows the book ($`\sqrt{2\varepsilon|q|/|q''|}`$), and step-size instances are drawn with $`p^*`$ between 1.0 and 1.8.
- **Added:** `.github/workflows/no_instances.yml`, the workflow the entry below describes; it was missing from the first upload.
- **Added:** the two notebooks the v1_35_1 entry below describes (Chapter 3 and Chapter 9); they were missing from the first upload.

---

## Chapter 3 instructor guide (2026-12-08)

- **New:** `instructors/ch03_instructor_guide.md`. Nine-part entries for the six core exercises (3.2, 3.3, 3.4, 3.5, 3.7, 3.8), triage lines for the other four, the next-turn rubric with a scored example, three oral-defense recipes, and the D3 tags, which are pending. It is public, and it holds recipes for test questions rather than the questions themselves.
- **New:** `instructors/checks/ch03_recipes.py`, which draws valid instances of every recipe and rejects invalid ones, and `instructors/figs/ch03_ucurve.py` with its figure, the verified U-curve for Exercise 3.3.
- **New:** `tools/check_no_instances.py` and the workflow `No held instances`. On every push it checks that no assessment instance for the current term has been committed, after a self-test on planted controls.
- **Changed:** the instructors page describes the nine-part entry, links the guide, and states the property a correct plot in its sample entry must show. The README's instructors line says the guide is public and that instances stay with each instructor.
- **Checked:** every number in the guide was recomputed, and the recipe self-test and a 300-seed sweep found no invalid instance passing and no valid instance misbehaving.

---

## v1_35_1: the gain from low-discrepancy sampling, in numbers (2026-12-08)

- **Changed:** the Chapter 9 notebook's comparison cell now runs 1000 replicates. It reproduces the book's new Table 9.1: with 128 points, the root-mean-square error is 0.053 for independent sampling, 0.030 for Latin hypercube and 0.0015 for scrambled Sobol'. Matching scrambled Sobol' with independent sampling takes about 1300 times as many runs.
- **Changed:** the Monte Carlo checks in the Chapter 3 notebook (Appendix F, correlated inputs) and the Chapter 9 notebook (the ANOVA example) draw 2^20 scrambled Sobol' points in place of 10^6 independent ones. The printed values are unchanged.

---

## v1_35_0: scrambled Sobol' is the default sampler (2026-12-08)

- **New:** `software/matlab/globalsa/sobol_sample.m`, the first M points of a scrambled Sobol' sequence on a box. It warns when M is not a power of two, and it never skips points.
- **Changed:** `saltelli_sample.m` now scrambles its Sobol' sequence ('MatousekAffineOwen') and no longer skips the first 1024 points. Its help text says that the default is the scrambled path, as the code always had it.
- **Changed:** the PRCC part of `run_global_sa_sir.m` and the Chapter 9 notebook draw scrambled Sobol' points (M = 512 and 256) in place of Latin hypercube samples. `lhs_sample.m` stays, as the alternative that the book's Section 9.2.3 compares.
- **Checked:** the Chapter 9 notebook reproduces the comparison behind Exercise 9.2. On an output with one interaction, scrambled Sobol' is about 20 times more accurate than Latin hypercube sampling, and the two tie on the additive part. `test_globalsa.m` gains three tests for `sobol_sample` (20 in all).

---

## Chapter 3 student guide (2026-12-08)

- **New:** `students/ch03_student_guide.md`, one entry per Chapter 3 exercise, in nine parts that follow the Learning
  Spiral of *Learning with AI*, Section 3.2: key idea, frame, commit and try, hints, your own check, the open
  solution, reflect, next questions, and when to come back. It also covers:
  - how to set up an AI study partner with the Study Partner Protocol;
  - the next-turn report, with a self-check rubric;
  - a worked next turn for Exercise 3.3.
- **Checked:** 128 checks, 0 failures. They cover:
  - the worked example's code, re-run against its table;
  - every "own check";
  - every phrase attributed to *Learning with AI* or the protocol;
  - every book reference.
- **Linked** from For students, the home page, For instructors, the sidebar, and the open solutions' header. The open
  solutions are otherwise unchanged.

---

## Website (2026-12-07)

The repository is now also a website, machyman.github.io/arriola2026sa, built by GitHub Pages with the Just the
Docs theme. No notebook, library function or draft changed.

- **Sections:** Home, The book, For students, For instructors, Software, Errata, Changelog, with site search.
- **For students:** how to use an open solution; the Chapter 3 open solutions move from `docs/` to `students/`,
  with their check script and its output (`students/checks/`).
- **For instructors:** the teacher's guide in preparation, its four-part entry, and a sample entry.
- **Software:** the notebook table and the notes on running and checking the notebooks move here from the README,
  unchanged. Each MATLAB folder has an index page, so the book's printed path `software/matlab/core/` opens on the
  website too.
- **Mathematics:** the open solutions use GitHub's math syntax, which github.com renders and the website typesets
  with KaTeX.
- **Errata:** a page, and issue templates for corrections, questions and suggestions.
- **Maintenance:** a monthly link check that opens an issue if a link breaks; `.gitattributes` keeps the PDF drafts
  out of release archives.

---

## v1_33_0 (2026-12-07)

The notebooks and the MATLAB library move to manuscript v1_33_0. The drafts in `docs/` stay at v1_28_0 until the
next posted version.

### Open by design
- Everything in this repository is public, solutions included. A teacher's guide will follow, written on the
  assumption that students may read every solution in it.
- **Open solutions to Chapter 3**, `docs/ch03_open_solutions.md`: the chapter summary and the ten solutions from the
  solutions manual, in Markdown. Every number was checked: 102 checks, 0 failures. The 81 recomputations are in
  `docs/checks/verify_ch03.py` (Python and NumPy only), with their output in `docs/checks/verify_ch03.out`.

### License
- The code, the solutions and the guides are released under the MIT License. The book's text is released under
  the same license from v1_33_0 on, as that version's copyright page states. `CITATION.cff` now states the license.

### Notebooks
- `ch04`: the 1%-of-peak check now finds the day the epidemic falls below 1% of its peak (about day 51) and checks
  that it stays below; the S_tauR(60) value is kept as a regression check of the figure.
- `ch06`: a book-reference comment updated to the current sentence.
- `ch08`: the SIS model is written with the transmission rate c*beta, as in the chapter, with a check that the
  split of c*beta into c and beta changes no index; a new check of kappa_2 at R0 = 3 with a 70-year lifespan.
- `ch09`: paired-difference intervals for the three Sobol estimates of the SIR example in the convergence
  discussion, each containing zero; a new cell finding the window in which tau_R leads c in |SI| (about days 43.9
  to 50.7); book-reference comments updated.

### MATLAB library
- `sensitivity_jacobian.m`: the default `h_min` is now 1e-10, as in the book's Section 3.6 template and the Python
  notebook (it was 1e-12). The header states the step rule the code uses, `h_scale*max(|p|, h_min/h_scale)`, and
  describes the error indicator the code computes; it had described a forward-difference ratio check that the code
  does not make. Only a parameter whose nominal value is near zero gets a different step.

---

## v1_28_0 (2026-11-08)

Extends v1_27_0 with methods treated in the books on uncertainty quantification, and gives the book a new subtitle.
Both drafts in `docs/` are replaced with v1_28_0, stamped "Draft" on every page. The notebooks and four MATLAB files
are updated to match.

### Book draft
- **Subtitle.** The book is now *Foundations of Sensitivity Analysis: From Local to Global Sensitivity*.
- **Further reading.** The Preface and Chapter 9 cite the books of McClarren (2018), Smith (2024) and Sullivan (2015)
  as further reading on uncertainty quantification. The sentence that implied a reading sequence is removed.
- **Independence.** Chapter 9 states that Sobol indices assume independent inputs, and that parameters estimated
  from data are seldom independent. Treating them as independent can rank them wrongly. A worked example gives
  covariance-based indices of 2/3, 2/3 and -1/3, and a negative estimate is not reported as an index.
- **Complex step.** Section 3.3.3 adds the complex-step derivative, with a comparison table, a curve on the
  U-curve figure and Exercise 3.10. Chapter 7 presents the complex step as forward-mode differentiation.
- **Correlated inputs.** Section F.4 adds the delta method with correlated inputs, checked against Monte Carlo,
  with Self-check F.3(b). Chapter 3 points to it.
- **Many inputs, one adjoint.** The Chapter 6 laboratory finds the sensitivity to ninety daily contact rates from
  one forward and one adjoint solve, with a new figure and Exercise 6.8.
- **Identifiability from data.** Section 8.6.1 asks which parameters weekly case counts can identify, through the
  singular values of the sensitivity matrix, the Fisher information and subset selection. Exercise 8.7 is new.
- **Derivative-based and active-subspace measures.** Section 9.7 adds derivative-based global sensitivity
  measures and active subspaces, with a new figure and Exercise 9.11.
- **Checking a fixed factor.** The Chapter 9 laboratory checks that fixing a parameter that screening found
  unimportant leaves the distribution of the output unchanged within sampling noise, with a new figure.
- The book is 293 pages, twelve more than v1_27_0. The bibliography is unchanged at 67 references.

### Solutions manual
- Worked solutions to Exercises 3.10, 6.8, 8.7 and 9.11 and to the new part (e) of Exercise 9.10. It is rebuilt
  as v1_28_0, with 106 pages, five more than v1_27_0, and its cross-references point to the v1_28_0 book.

### Code and notebooks
- The notebooks for Chapters 3, 6, 8 and 9 add cells for the new material, each checked by assertions against the
  numbers the book prints: the complex step and the correlated delta method (Chapter 3), the ninety contact rates
  (Chapter 6), subset selection (Chapter 8), and the fixed-factor check, derivative-based measures and active
  subspaces (Chapter 9).
- All nine notebooks and four MATLAB files carry the new subtitle in their headers.

## v1_27_0 (2026-11-07)

Revises v1_26_1 in notation, terminology and framing. The notation now follows the companion book on epidemic
modeling, and the text separates global sensitivity analysis from uncertainty quantification. Both drafts in `docs/`
are replaced with v1_27_0, stamped "Draft" on every page. The notebooks and the MATLAB library are updated to match.

### Book draft
- **Notation.** Symbols follow the companion epidemic-modeling book. The local sensitivity index is written
  Υ, Sobol indices use a calligraphic S, and the sample size is M. The SIR model is written with the force from
  infection α = cβS/N. Indices for time parameters are reported in durations.
- **Uncertainty quantification.** Uncertainty quantification is defined as in Smith (2024), Definition 9.1.
  Global sensitivity analysis is described as distinct from it: it apportions the variation of an output among
  the inputs, and it uses no data.
- **Citations.** McClarren (2018) and Sullivan (2015) are cited beside Smith (2024), in the same manner.
- **Terminology.** Parameters that enter a model only in a fixed combination, such as c and β in cβ, show
  "structural redundancy". The term replaces "structural correlation" and has a Glossary entry.
- **Turnover rate.** ν_m = 1/τ_m is named the turnover rate throughout.
- **Bibliography.** 67 references, two more than v1_26_1. Reference numbers after the new entries shift.
- The book is 281 pages, two fewer than v1_26_1.

### Solutions manual
- The same notation, terminology and turnover rate as the book. It is rebuilt as v1_27_0, so its
  cross-references point to the v1_27_0 book.

### Code and notebooks
- The MATLAB functions use the book's parameter names (c, tau_R, tau_m, gamma_R, nu_m), and the sample size is M.
- The notebooks use the same names and the term "structural redundancy". The Chapter 3 laboratory uses the SIR
  model with demography, as its text describes.

## v1_26_1 (2026-11-01)

Corrects citations in v1_26_0. Statements that cite a source were checked against the source itself, and the
references to Smith (2024) against its second edition. Where a source does not support a statement, the
statement is narrowed or the citation is removed. Both drafts in `docs/` are replaced with v1_26_1, stamped
"Draft" on every page. The notebooks and the MATLAB library are unchanged in this release.

### Book draft
- **Smith (2024).** References to Smith's *Uncertainty Quantification* now cite the second edition only, by
  its chapters and sections. The first edition is no longer cited. The Preface, Chapters 1, 5, 6, 8 and 9
  and Appendix A describe what the second edition covers. Chapters 1, 5 and 9 say that Smith's sensitivity
  matrix is the unscaled form of the book's sensitivity Jacobian.
- **Other citations.** Statements citing Cacuci (1981), Arriola and Hyman (2007), Anderson and May (1991),
  Box and Draper (1987), Saltelli and coauthors, Sobol' (2001), Owen (1997) and Iman and Conover (1982) were
  checked against those works, in Chapters 1 to 6, 8 and 9. Each is cut back to what its source says.
  Chapter 1's discussion of the sign of the sensitivity index now cites Arriola and Hyman (2009).
- **Bibliography.** 65 references, one fewer than v1_26_0: the first edition of Smith is removed, and the
  second edition's entry gives its series volume, 30. Reference numbers after the removed entry shift down by one.
- The book is 283 pages, two more than v1_26_0: Chapter 9 now ends on a right-hand page, so the
  appendices start two pages later.

### Solutions manual
- The text is unchanged. It is rebuilt as v1_26_1, so its cross-references point to the v1_26_1 book.

## v1_26_0 (2026-10-17)

Revises v1_25_0 throughout. A new Appendix F covers the probability the book uses. The notation is uniform,
every self-check answer and every exercise solution was recomputed, and the answers now sit at the end of each
chapter. Cross-references and citations were checked against their sources. Both drafts in `docs/` are
replaced with v1_26_0, stamped "Draft" on every page. All nine Python notebooks in `software/python/` change
with the text. The MATLAB library is unchanged in this release.

### Book draft
- **Appendix F, "Probability Toolkit."** A new appendix of about six pages: expectation, variance (the
  variance of U(0, 1), 1/12, worked), conditional expectation and the law of total variance on Chapter 9's
  model, covariance and correlation, and three self-checks. The Preface's prerequisites, To the Instructor
  and Chapters 1, 3, 8 and 9 point to it where the terms first appear. The book now has six appendices.
- **Forward and adjoint.** Section 1.2, Figure 1.2, Exercise 1.2 and the Chapter 1 summary say that forward
  and adjoint sensitivity analysis compute the same derivatives from opposite ends. The choice between them
  is one of cost: m + 1 solves against r + 1.
- **Accuracy.** Tables 3.1 and 7.2 and Chapters 4 and 7 tie accuracy to the solver tolerance. RelTol and
  AbsTol are defined at first use.
- **Notation.** The Notation section is the standard throughout. In Chapters 4, 5 and 7 a parameter is p and
  the quantity of interest q. The Jacobian is J_F, the vector adjoint carries its arrow, and the coupling
  coefficient is ω_ij. Chapter 6's control is p(t), as in Appendix E.
- **Self-checks.** Every self-check answer was recomputed from the question as printed, and the wrong ones
  are corrected. Self-checks are numbered within each chapter. Their answers are collected at the end of
  each chapter and appendix, linked both ways, and the Preface says where they are.
- **Pointers and counts.** Cross-references, section pointers and statements of scope were checked. Wrong
  pointers are fixed and broad claims narrowed. Solve and run counts follow Section 1.2's convention
  everywhere, Table 3.1's cost among them. Chapter 9's "factor of 5 to 10" is replaced by the computed case:
  65,536 evaluations against 14,336.
- **Exposition.** Terms are defined at first use, steps are written out, and captions say what each figure
  shows. Glossary entries are corrected. Section 7.1.5 has a new numbered table of the annuity's operation
  counts, Table 7.1, so Chapter 7's later tables renumber. Exercise 5.5(d) uses a latent period of 5.5 days, as in
  Exercise 2.5.
- **Citations.** Each citation was checked against the cited work. Statements the source does not support
  are narrowed, corrected or removed. Two references are added: Campolongo, Saltelli and Cariboni (2011) and
  Song, Nelson and Staum (2016). Several bibliography entries are corrected: DOIs, pages, editors and
  publication types.

### Solutions manual
- Every solution was recomputed against its exercise as printed. Wrong solutions are corrected, and
  solutions that answered a different question are rewritten. The manual follows the book's notation, its
  solve-count convention and its citations.

### Notebooks
- Chapter 1: checks the solve counts in the transport-model self-check.
- Chapter 2: new checks of printed numbers, among them relative changes of counts and probabilities.
- Chapter 3: checks the self-checks of Sections 3.2 to 3.6 and reads SciPy's default tolerances from the
  library.
- Chapter 4: checks two statements about the figure at R0 = 5.
- Chapter 5: the parameters are p1 and p2, as in the text. New checks of the solve counts on both routes,
  the preview self-check and Appendix A's ANOVA example.
- Chapter 6: checks the self-check on λ_I for J = S(T), and that Figure 6.2 moves by less than 2 percent of
  its peak without the demographic turnover term.
- Chapter 7: a new verification cell checks the self-check answers of Sections 7.1 to 7.4.
- Chapter 8: checks the conditioning of A(ε) and Appendix D's linear-oscillator self-check.
- Chapter 9: a new verification cell recomputes Appendix F's numbers three ways: exact arithmetic,
  quadrature and a seeded Monte Carlo sample. It also checks the screening cost comparison.

## v1_25_0 (2026-10-16)

Corrects errors found in a close reading of v1_24_0, in all nine chapters and in Appendices B to E, and
replaces both drafts in `docs/` with v1_25_0, stamped "Draft" on every page. Seven of the nine Python
notebooks in `software/python/` change with the text. The MATLAB library is unchanged in this release.

### Book draft
- **Counting solves.** Section 1.2 now states one convention, and Chapters 1 to 7 and the solutions follow
  it: the baseline solve always counts. Forward sensitivity analysis costs m + 1 solves for m parameters;
  the adjoint costs two solves for one quantity of interest and r + 1 for r. Table 5.1, Table 7.2 and the
  cost comparisons use one rule, the adjoint when m > r and forward sensitivities when m ≤ r. Headings
  that counted solves changed with it, for example "Two Solves Instead of Fifty-One" in Chapter 6.
- **Chapter 1.** The description of Figure 1.2 matches the figure. The self-check on the recovery period
  now gives an index of +1.0, since R0 is linear in τ_R. Example 1.1 is introduced as the example it is.
  The claim that every sensitivity method reduces to the normalized derivative is narrowed. The Preface
  no longer says that Chapter 1 has a laboratory.
- **Chapter 2.** Remark 2.3 no longer says I(t) reaches zero in finite time. The footnote on R0 with
  demography, the rate form of recovery, and the reading of negative indices for rates and durations are
  corrected.
- **Chapter 3.** The step-size workflow is retitled "Checking the Step with an Error Indicator": the
  forward and backward checks are one indicator, not two, and the rounding and truncation errors at the
  optimal step are stated correctly. The second-derivative example, the claim about correlated
  parameters, and the curvature note (q = √p: a 10% rise in p raises q by 4.88%, not 5%) are corrected.
- **Chapter 4.** "One linear solve per parameter" is limited to equilibrium outputs. The role of the
  Jacobian in explicit and implicit solvers, the normalization that equation (4.1) needs, and the
  accuracy of default solver tolerances are stated correctly. The two values of R0 compared for the
  time-dependent indices no longer behave "alike": the recovery-period index turns negative near day 62
  at the nominal value and stays positive at R0 = 5.
- **Chapter 5.** Section 5.5's model is a competition model, so the section is now "The Competitive
  Population" (it was "The Symbiotic Population"). Its forward problem is the nonlinear equilibrium
  condition; only the forward sensitivity equations are linear.
- **Chapter 6.** The integral of I(t) is infectious person-time. The functional g takes one argument list
  throughout. The second quantity of interest is S(T), a case the chapter's method covers. The vector
  adjoint carries its arrow in Figure 6.1 and the text.
- **Chapter 7.** The annuity example's operation counts follow one stated convention (Section 7.1.5): 6
  for the function, 33 for forward mode with three inputs, 21 for reverse mode. Reverse mode is counted
  as two passes. Table 7.2's caption, its decision rule and the gray-box infection rate are corrected.
- **Chapter 8.** A new Section 8.4.1, "What Is Differentiated Decides the Failure," gives one account of
  why local sensitivity analysis fails near thresholds and bifurcations: six cases, sorted by what is
  differentiated, each with what to compute instead. The Unifying Ideas, the conditioning rules, the
  meaning of small and near-zero indices, and the recommended procedure now agree with it.
- **Chapter 9.** PRCC is described as a partial correlation. The Jansen estimator is explained by the law
  of total variance. The sampler is named once: one scrambled Sobol' sequence, N a power of two. The worked
  example's 95% intervals now come from 32 independent scrambles; the row bootstrap is kept for IID
  samples. The variance estimate is the pooled variance of all 2N model runs, as computed. Figure 9.1's
  caption, Table 9.3's claims, the finite-difference cost 2m + 1, and Exercises 9.1 and 9.9 are corrected.
- **Appendices.** B.3, C.1.2 and D.4 agree with Section 8.4.1. In D.4 a period-doubling needs a multiplier
  through -1. Appendix E's linear program has new data, so the indices sum to 1 by strong duality
  (z* = 1715), and its exercise statement and answer agree.
- **Notation and glossary.** The note on λ and the scope of N_v and N_h are corrected; the glossary's
  bifurcation entry agrees with Section 8.4.1.

### Solutions manual
- Every solution affected by the corrections above follows the corrected text, including the solve
  counts, the operation counts of Exercises 7.1 and 7.5, the answers to Exercises 8.2 to 8.6, and the
  Chapter 9 sampler and intervals. The chapter summaries agree.

### Notebooks
- Chapters 1 and 5: the cost figures and solve counts follow the book's convention. Chapter 1 also checks
  the corrected self-check and Example 1.1.
- Chapter 3: checks the curvature note's 4.88%.
- Chapter 4: one check also cites a sentence the text added; a guard's tolerance is named. No computation
  changes.
- Chapter 7: computes the operation counts under the stated convention, plots passes rather than
  operations, and checks Appendix E's exercise with z* = 1715.
- Chapter 8: new checks of the recovery-rate index with demography and of Appendix C's eigenvalue
  example.
- Chapter 9: computes the worked example's intervals from 32 independent scrambles and keeps the
  bootstrap as the comparison.

## v1_24_0 (2026-10-11)

Adds the solutions manual to `docs/`, as a draft stamped on every page, and replaces the book draft with v1_24_0.
The notebooks and the MATLAB library are unchanged in this release.

### Solutions manual
- `docs/solutions_manual_v1_24_0.pdf` gives a worked solution to every exercise in the book. It is written for
  self-study as much as for use as an instructor's key, and it carries the same version as the book draft.

### Book draft
- The Preface names the solutions manual among the materials hosted here.
- To the Instructor notes that the worked solutions are public, so an exercise used for grading is best varied
  from its printed form.

## v1_23_0 (2026-10-11)

Replaces the book draft in `docs/` with v1_23_0, stamped "Draft" on every page, and updates six of the
nine Python notebooks in `software/python/`. The MATLAB library is unchanged in this release. This
release also carries the changes of v1_22_3 and v1_22_4, which were not posted on their own.

### Book draft
- Chapter 7 has a new figure, Figure 7.1: the computation graph of the annuity function in Section 7.1,
  drawn once for forward mode, one pass per input, and once for reverse mode, one backward pass for all
  three inputs. Its generator checks every derivative it draws before it writes the figure.
- Exercises 9.3 and 9.5 now state their parameter ranges as plus or minus 50 percent about the nominal
  values (v1_22_4).
- The Preface's statement on the use of generative AI tools now ties the reader's own check to the
  companion notebooks, which readers can run for themselves (v1_22_3).

### Notebooks
- Nine cells in the Chapter 1, 2, 3, 4 and 9 notebooks have new descriptive IDs, such as
  `ch01-printed-numbers` and `ch09-bootstrap-example`. Colab and GitHub do not display cell IDs.
- Two failure messages are reworded, in Chapter 4 (Test 6) and Chapter 5. They print only if a check
  fails.
- No computation changes; every check and every printed result is as in v1_22_2.

---

## v1_22_2 (2026-10-08)

Replaces the book draft in `docs/` with v1_22_2, stamped "Draft" on every page, and updates the nine
Python notebooks in `software/python/`. The MATLAB library is unchanged in this release.

### Book draft
- The Preface's statement on the use of generative AI tools, and the paragraph on the companion code in
  Chapter 1, now describe more precisely how the numbers the book prints are verified.

### Notebooks
- Each notebook gains checks of the numbers its chapter prints, at the printed precision. Across the nine
  notebooks, `assert` statements rise from 108 to 281.
- 190 checks end with a comment of the form `# book: FILE "TEXT"`. FILE is the LaTeX source of a chapter
  or appendix, and TEXT is source text from the line whose printed value the check reproduces, so each
  check can be traced to the sentence it supports.
- Chapter 9 gains a cell that reproduces the worked example of §9.5.1: the SIR model with three
  parameters c, beta and tau_R, a Saltelli design with N = 256, the Jansen estimators and 100 bootstrap
  resamples. Since v1_22_0 the book prints this cell's output.

## v1_22_1 (2026-10-08)

Replaces the book draft in `docs/` with v1_22_1, stamped "Draft" on every page. The notebooks and the
MATLAB library are unchanged in this release.

### Book draft
- Eight equation references are now generated by LaTeX instead of typed. Six had pointed at the wrong
  equation after earlier renumbering, in Chapters 5 and 6 and in Appendices B and E.
- Chapter 8: the range from e^-2 to e^2 is a factor of about 55 (e^4 = 54.6), not 53.
- Chapter 5: 51 solves against 2 is a factor of about 25.
- Figure 3.1 and the time-dependent index figure in Chapter 4: values set by floating-point rounding are
  now given as orders of magnitude, since their digits depend on the machine.
- Appendix A: the norm of f is 0.658 and the Cauchy-Schwarz bound 0.465 (printed as 0.657 and 0.464).

## v1_22_0 (2026-10-05)

Replaces the book draft in `docs/` with v1_22_0, stamped "Draft" on every page like its
predecessor. The notebooks and the MATLAB library are unchanged in this release.

### Book draft
- §9.5.1, the worked example on bootstrap confidence intervals: the third parameter is now the
  infectious period τ_R rather than the recovery rate, so the three first-order indices are equal,
  as the text says. Every number in the example was regenerated.
- One exercise names its section by reference instead of by number. It prints the same.

## v1_21_5 (2026-09-25)

Brings five notebooks up to the current draft, replaces the book PDF with the current draft, removes
the solutions manual PDF, and corrects the README.
**If you ran `ch04_analytic_forward_sensitivity_analysis.ipynb` from an earlier revision, run it
again.** One of its changes alters a computed result.

### Notebooks
- `ch04_analytic_forward_sensitivity_analysis.ipynb`: the forward solve used to normalize the
  time-dependent sensitivity index omitted the demographic terms that the sensitivity solve
  includes. It now carries them, and the normalized curve changes slightly. A new verification
  cell checks the numbers Chapter 4 prints against closed forms.
- `ch02_local_sa.ipynb`: a second verification cell checks the worked examples in Sections 2.1,
  2.4.2, 2.4.4 and 2.4.5 at the precision the book prints them.
- `ch05_the_adjoint_in_linear_algebra.ipynb`: a new cell computes the competitive Lotka-Volterra
  equilibrium behind the verification table in Chapter 5 and checks it.
- `ch08_caveat_emptor.ipynb`: new checks on the Section 8.3 self-check (determinant, condition
  number, solution and sensitivity index).
- `ch09_global_sa.ipynb`: two new verification cells, one for the ANOVA worked example of
  Section 9.4.2 in exact rational arithmetic, one for the Morris walkthrough of Section 9.6.

The other four notebooks and the MATLAB library are unchanged.

### `docs/`
- The v1_21_0 book is replaced by the v1_21_5 draft, `sensitivity_analysis_book_v1_21_5.pdf`.
- The v1_21_0 solutions manual is removed. Both v1_21_0 PDFs carried errors since corrected.

### README and citation
- The README describes what the notebooks check in the book's terms. It no longer implies that a
  notebook which runs cleanly has confirmed every number in its chapter.
- Chapter titles match the book; notebook names link to the files.
- Removed: the note on planned ports and a dependency on `SALib` that no notebook has.
- The `docs/` description names the book draft, the only PDF now posted.
- The development-tools note is replaced by a summary of the book's declaration on the use of
  AI tools.
- `CITATION.cff` records version v1_21_5.

---

## v1_21_0 — 2026-09-05

Corrects errors in the companion code found in review and in the verification
work that followed. **If you ran the MATLAB adjoint or the Sobol routines from an
earlier revision, take this update.** Several of these changes alter computed
results, not just wording.

### MATLAB, adjoint

`sir_adjoint_rhs.m` now integrates the book's adjoint equation directly,
`-d(lam)/dt = J^T lam + grad_g`. It previously passed `grad_g - J'*lam`, and
`run_sir_adjoint.m` compensated with four leading minus signs in the sensitivity
integrals. The pair returned the right indices for the shipped example while
matching neither the adjoint equation nor the sensitivity formula in the text, so
any modified or extended use of it rested on an inconsistent convention. Both
files are corrected together.

### MATLAB, forward sensitivity

`sir_jacobian.m` returns to the constant-N form of the Jacobian given in the
book. `test_fse_adjoint.m` no longer asserts that the Jacobian columns sum to
zero: that identity belongs to a state-dependent-N convention the book does not
use, and the assertion is what kept the two in disagreement. It now compares
entrywise against the book's equation.

### MATLAB, global sensitivity analysis

`saltelli_sample.m` defaults to the quasi-Monte Carlo path, and
`run_global_sa_sir.m` uses `N = 2048` and engages that path at both call sites.
The text justifies a power-of-two sample size by the balance property of a
Sobol' sequence; the shipped default had been pseudo-random, so the
justification described a sampler the code never used.

### Python

`ch09_global_sa.ipynb` draws a genuine Sobol' sequence through
`scipy.stats.qmc.Sobol` rather than independent uniform samples, uses
`N = 2048`, and no longer carries stray editing text in its source.
`ch06_adjoint_odes.ipynb` ships with no stored outputs, and its
finite-difference cross-check now differences the full demographic model across
all four parameters rather than a closed SIR across three.

### Documents

Book and solutions manual refreshed to v1_21_0. The book is now typeset in
SIAM's book class, the format it is being prepared for, so its page count changes
from 204 to 257; the earlier figure was a letter-size proxy and not a change in
content. The solutions manual is 97 pages. The v1_19_1 PDFs were removed rather
than kept alongside, so that `docs/` holds one current copy of each.

**Contents:** 9 Python notebooks, 21 MATLAB files.
**Build status:** both volumes compile with no errors, no undefined references
and no undefined citations.

---

## v1_19_1 — 2026-08-25

The state of the repository before the release above. Nine Python notebooks, one
per chapter, each running end to end in Colab; a MATLAB library of 21 files
across `core`, `fse`, `adjoint`, `globalsa` and `tests`; and the compiled book
and solutions manual in `docs/`.

The repository was not updated at v1_20_0. The v1_21_0 release above carries the
changes from both revisions.

---

## Before v1_19_1

The repository was reorganised at v1_18_1 into the present
`software/{python,matlab}` layout. Entries before that point described the
writing of the book rather than changes to these materials and are not
reproduced here. They remain in the Git history.
