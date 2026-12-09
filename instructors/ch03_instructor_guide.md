# Chapter 3. Computing Sensitivity in Practice: instructor guide

*Foundations of Sensitivity Analysis: From Local to Global Sensitivity*, by Leon M. Arriola and James M. Hyman.
A guide to teaching the ten exercises of Chapter 3. It goes with the
[Chapter 3 student guide](../students/ch03_student_guide.md) and the
[Chapter 3 open solutions](../students/ch03_open_solutions.md). Chapter, section, equation and table numbers are
those of the book's PDF edition.

**Written to be read by students.** A student who wants an answer can get one from a model, so keeping answers
secret prevents no cheating. This guide is open, and we wrote it as if students will read it. A student who does
loses nothing, and may gain. Teaching moves keep their value when a student has seen them; assessment items do
not. So the guide holds no assessment items. It holds recipes for them, and you keep only the instances you make
for your own term.

**License.** Released under the MIT License, as the book's text and the companion code are.

---

## How an entry works

Six exercises are core and get a full entry. Each entry has nine parts, in this order.

| # | Part | What it gives you |
|---|---|---|
| 1 | Key idea and goal | The book's idea the exercise serves, and a goal stated as something a student can do or say |
| 2 | Before they calculate | One question that asks for a prediction or a choice of method |
| 3 | Wrong answer | A plausible wrong answer, what it reveals, and a question that lets the student find the error |
| 4 | The model's slip | Where a model typically loses credit on this exercise, from our dated records |
| 5 | Checked answer | The answer, with a check value, verified independently |
| 6 | Follow-up | A transfer question the original answer does not settle |
| 7 | Optional | An extra problem, a prop or a visualization, each serving part 2, 3 or 6 |
| 8 | Variant recipe | What changes, what stays, and what invalidates an instance |
| 9 | Triage | Core or optional, class time, and where the graded weight sits |

The key ideas are the book's eight, I1 to I8, listed in the student guide. A variant recipe names the idea it
certifies. That label is a stand-in until the book has a map of competencies.

**Part 4 is pending.** We are grading how models do on these exercises. Until those grades are in, part 4 reads
[SLIP: pending D3 grades]. When it is filled, it will be dated and will name no product.

**Graded weight.** The exercises are practice, and their solutions are open. The grade rests on next-turn reports
(the rubric below) and on unassisted checks with fresh variants, made from the recipes, in class or orally.

## Triage

| Exercise | Key idea | Status | Class time |
|---|---|---|---|
| 3.1 | I6 | Optional: a warm-up before 3.3 | 10 minutes |
| 3.2 | I5 | Core | 15 minutes |
| 3.3 | I6 | Core | One period, with the plot made live |
| 3.4 | I3 | Core | 20 minutes |
| 3.5 | I4 | Core | 20 minutes |
| 3.6 | I1 | Optional: the black-box SEIR model | 15 minutes |
| 3.7 | I5 | Core | One period, or homework with an oral defense |
| 3.8 | I8 | Core | 20 minutes |
| 3.9 | I6 | Optional: a source for oral defense | 15 minutes |
| 3.10 | I6 | Optional: the complex step, after 3.3 | 20 minutes |

Move any exercise between the lists to suit your course.

---

## Exercise 3.2

1. **Key idea and goal (I5).** Forward and adjoint methods trade cost against the number of parameters and
   outputs; the problem's shape picks the method. The student can count model runs for each method of Table 3.1
   and say why the count ignores the number of outputs, except for the adjoint.
2. **Before they calculate.** "One run of the model returns all four outputs. How many runs does a centered
   difference need for 15 parameters?"
3. **Wrong answer.** "$`m \times r = 60`$." It counts entries of the Jacobian, not runs of the model. Ask: "Write
   out the parameter vectors your code sends to the model. How many are there, and which outputs come back from
   each?"
4. **The model's slip.** [SLIP: pending D3 grades]
5. **Checked answer.** Forward difference 16 runs, centered 31, fourth order 61, complex step 15 complex runs,
   forward sensitivity 16 solves, adjoint 5 solves. At 30 seconds a run, the centered Jacobian takes 930 seconds,
   about 15.5 minutes. It outgrows a three-hour budget near $`m = 180`$. Check: for $`m = 2`$ the centered stencil
   has $`2m + 1 = 5`$ distinct parameter vectors.
6. **Follow-up.** "With three hours at 30 seconds a run, what is the largest $`m`$ each method can handle?" The
   budget is 360 runs: a forward difference handles $`m = 359`$ and a centered difference $`m = 179`$. The adjoint's
   cost does not grow with $`m`$ at all. The question runs the count backwards, which the original answer does not
   do.
7. **Optional.** A grid on the board, with $`m`$ down the side and $`r`$ across, filled in by the class. The
   centered column does not change along a row, which settles the wrong answer of part 3.
8. **Variant recipe (certifies I5, stand-in).** Change $`m`$ (8 to 40), $`r`$ (2 to $`m/3`$) and the time per run (10
   to 60 seconds). Keep the six methods of Table 3.1 and a budget question. An instance with $`r \ge m`$ is not a
   variant: the adjoint is no longer cheaper than a forward difference, and part (c) asks a different question.
9. **Triage.** Core; 15 minutes.

## Exercise 3.3

1. **Key idea and goal (I6).** A finite-difference estimate trades truncation error against rounding error, so a
   smaller step is not always better. The student can say why the error curve turns up for small $`h`$, and which
   term sets each branch.
2. **Before they calculate.** "Which way will the error go as $`h`$ shrinks from $`10^{-1}`$ to $`10^{-14}`$, and why?"
3. **Wrong answer.** "The error keeps falling." It reveals a model of error with truncation only. Ask: "What does
   the computer store for $`q(p^* + h)`$ and $`q(p^* - h)`$ when $`h = 10^{-14}`$, and what is left when you subtract
   them?"
4. **The model's slip.** [SLIP: pending D3 grades]
5. **Checked answer.** The exact derivative is $`q'(p^*) = -0.3092`$. The smallest error is
   $`4.3\times10^{-11}`$, at $`h = 10^{-6}`$, and equation (3.9) gives $`h^* \approx 7.9\times10^{-6}`$, within a
   decade. Check: on the right branch the error is close to $`h^2|q'''(p^*)|/6 = 2.23\,h^2`$; at $`h = 10^{-3}`$
   both are $`2.2\times10^{-6}`$.
6. **Follow-up.** "Before running it, predict how the best step changes if the computation is done in single
   precision." Equation (3.9) with single-precision rounding gives $`h^* \approx 6.4\times10^{-3}`$. On a fine grid
   the measured optimum is $`1.8\times10^{-3}`$, within a decade.
7. **Optional.** The plot itself is the visualization. A correct one, on log-log axes, shows a straight branch of
   slope 2 for large $`h`$, a ragged branch that rises as $`h`$ falls for small $`h`$, and a minimum between them, near
   $`10^{-6}`$. Our verified version is below; its generator, [ch03_ucurve.py](figs/ch03_ucurve.py), measures all
   three properties (slopes 2.00 and $`-1.00`$) and fails if any is lost.

   ![Centered-difference error against h for sin(p^2) at p* = 1.3, with a slope-2 branch on the right, a ragged rising branch on the left, and a minimum near 1e-6](figs/ch03_ucurve.png)
8. **Variant recipe (certifies I6, stand-in).** Change the function and the point. Keep a smooth function with
   $`q`$ and $`q'''`$ well away from zero, varying on the scale of $`p^*`$, as (3.9) assumes:
   $`|q'''| \approx |q|/|p^*|^3`$, so that $`(3\varepsilon_{\text{mach}}|q|/|q'''|)^{1/3}`$ and (3.9) agree within
   half a decade. A point where $`q''' = 0`$ is not a variant: the right branch's slope changes from 2 to 4 and the
   optimum moves (at $`p = 1.4747`$, slope 4.00 and optimum $`10^{-4}`$). A point where $`q = 0`$ is reserved for the
   next turn. Judge an instance, and a student's optimum, by the two fitted branches, not the lowest point, which
   sat more than 1.5 decades from (3.9) in 34 of 1000 valid instances.
9. **Triage.** Core; one class period, with the plot made live.

## Exercise 3.4

1. **Key idea and goal (I3).** Local SA is a linearization, with all the limitations that implies. The student
   can say which second derivatives of $`\mathcal{R}_0 = c\beta\tau_R`$ vanish, which do not, and why the
   second-order estimate is exact here.
2. **Before they calculate.** "Raise $`c`$ and $`\beta`$ by 10% each. Will the first-order estimate of the change in
   $`\mathcal{R}_0`$ be too high or too low?"
3. **Wrong answer.** "The Hessian is zero, because $`\mathcal{R}_0`$ is linear." Only its diagonal is zero. It
   reveals "linear in each variable" read as "linear". Ask: "Double $`c`$ and $`\beta`$ together. Does
   $`\mathcal{R}_0`$ double?"
4. **The model's slip.** [SLIP: pending D3 grades]
5. **Checked answer.** The pure second derivatives are all zero. The cross derivatives are $`\tau_R`$, $`\beta`$
   and $`c`$. With $`\mathcal{R}_0^* = 2.1`$, the first-order estimate is 0.42, the second-order term is 0.021, and
   their sum 0.441 is the exact change. Check: $`(1.1\cdot1.1 - 1)\times 2.1 = 0.441`$.
6. **Follow-up.** "Raise $`c`$ by 10% and lower $`\beta`$ by 10%. What does the first-order estimate predict, and
   what happens?" The first-order estimate predicts no change. The exact change is $`-0.021`$, all of it from the
   cross term. The original answer cannot settle this, because there the first-order term carried most of the
   change.
7. **Optional.** An extra problem: for $`\mathcal{R}_0 = \sqrt{c\beta\tau_R}`$ the pure second derivatives are
   not zero. It separates "linear in each variable" from "no curvature", the error of part 3.
8. **Variant recipe (certifies I3, stand-in).** Change the nominal values, which two parameters move, and the
   two changes (each 5% to 30% in size, of either sign). Keep a product of the three parameters, each to the
   first power. An instance in which a moved parameter has an exponent other than 1 is not a variant: its pure
   second derivative is no longer zero, so the second-order estimate is no longer exact.
9. **Triage.** Core; 20 minutes.

## Exercise 3.5

1. **Key idea and goal (I4).** A sensitivity index describes a model, not the world. The student can compute the
   total-derivative index and say what it assumes that the model cannot supply.
2. **Before they calculate.** "Which is larger, the standard index for $`c`$ or the total-derivative index? Would
   your answer change if the link between $`c`$ and $`\beta`$ came from crowding?"
3. **Wrong answer.** "The coupling is the correlation coefficient." It reveals equation (3.13) read as a
   statistic rather than a rate. Ask: "If $`c`$ rises 10%, by how many percent does $`\beta`$ move, and where in the
   problem does that number come from?"
4. **The model's slip.** [SLIP: pending D3 grades]
5. **Checked answer.** Both standard indices are 1. The coupling is $`\omega_{c\beta} = 0.6`$, so the
   total-derivative index is 1.6. A 10% cut in $`c`$ lowers $`\mathcal{R}_0`$ by about 16% if the coupling is causal,
   and by 10% if it comes from a shared driver. Check: raising $`c`$ by 1% and $`\beta`$ by 0.6% raises
   $`\mathcal{R}_0`$ by 1.606%.
6. **Follow-up.** "Cut $`c`$ by 50%. How far off is the first-order forecast?" It predicts an 80% cut. If $`\beta`$
   scales as $`c^{0.6}`$, the exact cut is 67.0%; if $`\beta`$ falls by 30%, it is 65%. The answer depends on how
   the coupling is written, which data at one nominal point cannot decide.
7. **Optional.** An extra problem: if $`\beta`$ falls 6% when $`c`$ rises 10%, the total-derivative index is 0.4,
   and distancing helps less than the standard index says. It tests the prediction of part 2 from the other
   side.
8. **Variant recipe (certifies I4, stand-in).** Change the co-movement ($`x`$% in $`c`$ with $`y`$% in $`\beta`$, of
   either sign) and the exponents in $`\mathcal{R}_0 = c^a\beta^b\tau_R`$ ($`a`$ and $`b`$ from 1/2, 1 and 2). Keep a
   stated rate of co-movement and a policy that acts on $`c`$ alone. The total-derivative index is $`a + b\,y/x`$. An
   instance with $`y = 0`$ is not a variant, since the two indices then agree; nor is a coupling given only as a
   correlation coefficient, since (3.13) needs a slope.
9. **Triage.** Core; 20 minutes, with time for the causal question.

## Exercise 3.7

1. **Key idea and goal (I5).** Forward and adjoint methods trade cost against the number of parameters and
   outputs; the problem's shape picks the method. The student can cost a design, say what each check catches,
   and name a case where local SA misleads.
2. **Before they calculate.** "Before you design anything, estimate the total computing time to the nearest
   hour."
3. **Wrong answer.** "Three outputs, so three Jacobians: 228 minutes before any check." It counts outputs as
   runs. Ask: "What does one run of the model return?" This is the wrong answer of Exercise 3.2 in a design.
4. **The model's slip.** [SLIP: pending D3 grades]
5. **Checked answer.** Centered differences: 19 runs, 76 minutes; a forward difference would take 40. The step
   check at $`h_j/10`$ and $`10h_j`$ adds 36 runs, for 55 runs and about 220 minutes. Checks before reporting: an
   analytic $`\mathcal{R}_0`$ output, the Euler sum (the degree of homogeneity, not 1), signs, and correlations
   above 0.5. Check: list every run, $`1 + 18 + 18 + 18 = 55`$.
6. **Follow-up.** "Each run takes 4 hours, not 4 minutes. Which parts of your design survive?" One centered
   Jacobian now takes 76 hours, the full step check 220 hours, and a forward Jacobian 40 hours. A good answer
   says what is lost in trust when the step check goes, and how to keep part of it.
7. **Optional.** Pairs swap designs and each names the weakest part of the other's, without a tutor. It brings
   out the wrong answer of part 3 when it is there.
8. **Variant recipe (certifies I5, stand-in).** Change the number of parameters (4 to 20), of outputs (1 to 5),
   and the time per run (1 to 10 minutes). Keep a centered Jacobian with a three-step check, and a model with a
   threshold for part (f). An instance in which one centered Jacobian takes more than an eight-hour day is not a
   variant: the question changes from how to design the study to whether it can be run.
9. **Triage.** Core; one class period, or homework with an oral defense (recipe B below).

## Exercise 3.8

1. **Key idea and goal (I8).** A result someone else computed is checked for the question it answers and what it
   assumes. The student can size the rounding error at the colleague's step, name a diagnostic that would catch
   it, and say what the correlation leaves unchecked.
2. **Before they calculate.** "How many correct digits does a forward difference keep at $`h = 10^{-12}`$?"
3. **Wrong answer.** "Rounding error exists, so the result may be off." True, but unsized. It reveals the habit
   of naming an error without estimating it. Ask: "How large is $`\varepsilon_{\text{mach}}/h`$ at
   $`h = 10^{-12}`$, and how many digits does that leave?"
4. **The model's slip.** [SLIP: pending D3 grades]
5. **Checked answer.** The rounding error is about $`2\times10^{-4}`$, so about four digits survive. At the best
   forward step, near $`1.5\times10^{-8}`$, the error is about $`10^{-8}`$, four orders smaller. The diagnostic is the
   U-curve: recompute across several decades of $`h`$ and look for a plateau. Check: the forward difference of
   $`e^p`$ at $`p = 1`$ with $`h = 10^{-12}`$ has relative error $`1.6\times10^{-4}`$, or 3.8 digits.
6. **Follow-up.** "The model's output is accurate to only 9 digits, because of a solver tolerance. Where is the
   best forward step now?" Near $`\sqrt{10^{-9}} \approx 3\times10^{-5}`$; on a decade grid the measured best is
   $`10^{-4}`$, with relative error $`4.3\times10^{-5}`$. The floor is now set by the solver, not the arithmetic.
7. **Optional.** Pair part (d) with Exercise 3.5: ask which coupling the colleague's calibration data could
   support, and what it would take to know.
8. **Variant recipe (certifies I8, stand-in).** Change the reported step ($`10^{-10}`$ to $`10^{-13}`$), the method
   (forward or centered), and the function for the student's own check. Keep a stated reason that is right as far
   as it goes. An instance whose step is at or above the method's best step ($`\sqrt{\varepsilon_{\text{mach}}}`$
   forward, $`\varepsilon_{\text{mach}}^{1/3}`$ centered) is not a variant: there is no rounding problem to find.
9. **Triage.** Core; 20 minutes. A good source for oral-defense recipe C.

---

## The optional exercises

- **Exercise 3.1 (I6).** A warm-up before 3.3: ten minutes, two sources of error, one sketch.
- **Exercise 3.6 (I1).** The black-box SEIR model. Use it when time allows; its point is that the
  parameterization, rates or durations, decides the sign of an index.
- **Exercise 3.9 (I6).** A critique of a published claim. Use it as a source for oral-defense recipe A.
- **Exercise 3.10 (I6).** The complex step. Point to it from the follow-up of 3.3, when a student asks how to
  avoid the trade.

## Grading next-turn reports

A next-turn report takes an exercise one question further (the student guide gives its eight parts). Score each
criterion 0, 1 or 2.

| Criterion | 2 | 1 | 0 |
|---|---|---|---|
| Before the check | A specific prediction and a reasoned account of a real discrepancy | Present but generic | Missing, or reads as written after the solution |
| Question | Names a move, stays in scope, tests the key idea | In scope, but peripheral to the idea | Off scope, or restates the exercise |
| Prediction | Specific and dated before the work | Vague | Missing |
| Evidence | Re-runnable and sufficient | Partial | Missing, or cannot be checked |
| Second check | Independent and apt | Weak or dependent on the tutor | Missing |
| What it showed | Connects the result to the key idea | Describes the result only | Missing |
| Disclosure | Complete | Partial | Missing where a model was used |

**A scored example.** We constructed this report to show mixed scores; no student wrote it. The student guide's
worked report on Exercise 3.3 scores 2 throughout.

> **Exercise 3.4, key idea I3.** *Before the check:* I thought my answer would be close, and it was. *Question:*
> where does it break? Raise $`c`$ by 10% and lower $`\beta`$ by 10%. *Prediction:* the change will be small.
> *Evidence:*
>
> ```python
> c, b, t = 5.0, 0.06, 7.0
> R0 = c * b * t
> first = b * t * (0.1 * c) + c * t * (-0.1 * b)
> second = t * (0.1 * c) * (-0.1 * b)
> exact = (1.1 * c) * (0.9 * b) * t - R0
> print(f"{first:.3f} {second:.3f} {exact:.3f}")
> ```
>
> It prints `0.000 -0.021 -0.021`. *Second check:* the tutor confirmed my numbers. *What it showed:* the first
> order gives 0 and the exact change is $`-0.021`$. *Disclosure:* I used a tutor set up with the Study Partner
> Protocol to check my numbers; I wrote and ran the code.

| Criterion | Score | Why |
|---|---|---|
| Before the check | 1 | Present, but "close" names no prediction and no difference |
| Question | 2 | Names a move, stays in the chapter, and tests the linearization |
| Prediction | 1 | "Small" has no number or sign |
| Evidence | 2 | The code re-runs and prints all three numbers |
| Second check | 1 | It rests on the tutor |
| What it showed | 1 | It reports the numbers but not why the first order is blind here |
| Disclosure | 2 | Says what the tutor did and what the student did |

Total 10 of 14. The fastest gain is in "What it showed": the first-order estimate is zero because the two first-order effects
cancel, and the whole change is the interaction that local SA leaves out.

## Oral defense

Two or three minutes, one question, at the board. Each recipe says what changes, what stays, what invalidates an
instance, and what a passing answer contains. Make a fresh instance for each student.

**Recipe A. Choose and defend a step size** (from Exercises 3.3 and 3.9).
- *Changes:* the function, the point, the precision (double or single) and the method (forward or centered).
- *Stays:* a smooth function and a stated precision.
- *Invalid:* a point where the truncation term vanishes ($`q'' = 0`$ for a forward difference, $`q''' = 0`$ for a
  centered one), since the balance no longer sets the step; or one where $`q`$ does not vary on the scale of $`p^*`$.
  Equations (3.8) and (3.9) assume it does, $`|q''| \approx |q|/|p^*|^2`$ and $`|q'''| \approx |q|/|p^*|^3`$; accept
  an instance when the balance step of Section 3.3 and the printed rule agree within half a decade.
- *A passing answer* names both errors, gives the step from equation (3.8) or (3.9) at the right precision, and
  says how to check it: move $`h`$ a decade each way and compare.

**Recipe B. Count and defend the cost of a design** (from Exercises 3.2 and 3.7).
- *Changes:* the numbers of parameters and outputs, the time per run, and the budget.
- *Stays:* the methods of Table 3.1.
- *Invalid:* an instance with as many outputs as parameters, when the question asks why the adjoint wins.
- *A passing answer* counts the runs for each method, says why outputs add no runs except for the adjoint, and
  picks a method that fits the budget.

**Recipe C. Audit a reported index table** (from Exercise 3.8).
- *Changes:* the reported step, the method, the model, and a note on correlated parameters.
- *Stays:* a stated reason that is right as far as it goes.
- *Invalid:* a table computed at or near the best step with no correlation note, since there is nothing to find.
- *A passing answer* sizes the error at the reported step, names a diagnostic that would catch it, and says what
  one-at-a-time indices mean when parameters are correlated.

## How models do on these exercises

| Exercise | Tag |
|---|---|
| 3.1 | [D3 TAG: pending D3 grades] |
| 3.2 | [D3 TAG: pending D3 grades] |
| 3.3 | [D3 TAG: pending D3 grades] |
| 3.4 | [D3 TAG: pending D3 grades] |
| 3.5 | [D3 TAG: pending D3 grades] |
| 3.6 | [D3 TAG: pending D3 grades] |
| 3.7 | [D3 TAG: pending D3 grades] |
| 3.8 | [D3 TAG: pending D3 grades] |
| 3.9 | [D3 TAG: pending D3 grades] |
| 3.10 | [D3 TAG: pending D3 grades] |

Each tag will give the date and the models tested. Models change, so we re-check the tags and the slips before
each term. Treat a tag more than a term old as a guess.

## What you keep

Only your own term's instances: the variants you make from the recipes, and the oral-defense questions you will
ask. A public recipe lets students practise the whole family, which is practice of the skill, not a leak. The force
of an unassisted check comes from fresh numbers and the unassisted setting. No model is needed to make an
instance: [ch03_recipes.py](checks/ch03_recipes.py) draws valid instances of every recipe and rejects invalid
ones, with a seed you choose and keep.
