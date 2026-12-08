# Chapter 3. Computing Sensitivity in Practice: student guide

*Foundations of Sensitivity Analysis: From Local to Global Sensitivity*, by Leon M. Arriola and James M. Hyman.
A guide to the ten exercises of Chapter 3, for a reader who studies with or without an AI tutor. It goes with the
[Chapter 3 open solutions](ch03_open_solutions.md). Chapter, section, equation and table numbers are those of the
book's PDF edition.

**License.** Released under the MIT License, as the book's text and the companion code are.

---

## How an entry works

Every exercise gets the same nine parts. They follow the Learning Spiral of *Learning with AI*, Section 3.2: frame
the question, try to solve it, ask for help, work independently, verify, reflect and disclose, then frame the
deeper question the first one opened.

| # | Part | What you do | Spiral step |
|---|---|---|---|
| 1 | Key idea | Read which of the book's big ideas the exercise serves | (orientation) |
| 2 | Frame | Say what the exercise asks; if stuck, find the first step you cannot follow | Frame the question |
| 3 | Commit and try | Write a prediction and how sure you are, then make a real attempt | Try to solve |
| 4 | If stuck | Take one hint at a time, back to the problem after each; finish with the tutor closed | Ask for help; work independently |
| 5 | Your own check | Check your answer a second way, without the solution or the tutor | Verify |
| 6 | Open solution | Compare, and note where your attempt differed and why | Verify |
| 7 | Reflect, and what it means | Say why each step works and what changes if an assumption is weakened; write what the result says about the model | Reflect and disclose |
| 8 | Next turn | Pick a further question, predict, work it, check it, report | Frame a deeper question |
| 9 | Return | Retry named exercises in one to three days, mixed and unassisted | (spacing) |

The book's big ideas, which the entries name as I1 to I8:

| | Idea |
|---|---|
| I1 | The sensitivity index is a normalized derivative. |
| I2 | The adjoint is the transpose, in whatever space you work. |
| I3 | Local SA is a linearization, with all the limitations that implies. |
| I4 | A sensitivity index describes a model, not the world. |
| I5 | Forward and adjoint methods trade cost against the number of parameters and outputs; the problem's shape picks the method. |
| I6 | A finite-difference estimate trades truncation error against rounding error, so a smaller step is not always better; the complex step and algorithmic differentiation avoid the trade. |
| I7 | Global sensitivity apportions output variance to inputs and their interactions. |
| I8 | The decision a result informs chooses the index; a result someone else computed is checked for the question it answers and what it assumes. |

## Set up your study partner once

You can work every entry alone. If you use an AI tutor, set it up once, so it helps you learn instead of doing the
work for you.

1. **Paste the Study Partner Protocol** as your first message. It is in the *Learning with AI* companion
   materials, [companion/spp](https://machyman.github.io/hyman2026learning/companion/spp/). Among its rules: the
   tutor asks what you have tried before it helps, gives hints rather than full solutions, and stays inside what your
   course has covered.
2. **Tell it where you are.** Paste this pin, edited to fit your course. As the protocol's notes say, you almost
   never need to upload the book itself.

```text
I am studying Chapter 3, "Computing Sensitivity in Practice," of Foundations of Sensitivity
Analysis by Arriola and Hyman. The book's chapters are: 1 Introduction and Overview;
2 Measuring Local Sensitivity; 3 Computing Sensitivity in Practice; 4 Analytic Forward
Sensitivity Analysis; 5 The Adjoint in Linear Algebra; 6 The Adjoint for Dynamical Systems;
7 Adjoint Sensitivity in Practice; 8 Caveat Emptor, Limitations of Local SA; 9 Global
Sensitivity Analysis and Sobol Indices. We have covered Chapters 1 to 3: sensitivity indices,
finite differences, the U-curve and the optimal step, the complex step, second-order terms,
and correlated parameters. We have not covered Chapters 4 to 9. The course is applied and
computational; we compute in Python notebooks.
```

Four entries below carry a tutor prompt for one moment where a tutor helps most. Use it only after your own attempt.

## The next-turn report

The exercises are practice, and their solutions are open. What you hand in is a next-turn report: one page at most,
on a further question you asked after an exercise. One or two a week is typical. A report has eight parts, in this
order.

1. **Exercise and key idea.** The number, and the idea it serves.
2. **Before the check.** The prediction and attempt you made before reading the open solution, and one place where
   your attempt differed from it, with the reason. This part is graded for candor, not correctness.
3. **The question.** Your next question, the move it makes, and why it tests the key idea.
4. **Prediction.** What you expected, written before you worked the question.
5. **Evidence.** The computation, with code or a table, or the derivation, in a form someone else can re-run or
   re-check.
6. **Second check.** How you checked the result without the tutor.
7. **What it showed.** What the turn showed about the key idea, including what surprised you.
8. **Disclosure.** What any AI did, what you did, and what you checked yourself.

**Check your own report.** Score each question 0, 1 or 2 before you hand it in.

| Criterion | Ask yourself |
|---|---|
| Before the check | Did I write a specific prediction before reading the solution, and explain one real difference? |
| Question | Does my question name a move, stay inside the chapter, and test the key idea? |
| Prediction | Did I write down a specific expectation before doing the work? |
| Evidence | Could someone re-run or re-check my work from what I wrote, and is it enough? |
| Second check | Did I check the result in a way that does not depend on the tutor? |
| What it showed | Do I connect the result to the key idea, rather than only describe it? |
| Disclosure | Did I say what any AI did and what I checked myself? |

A tutor can critique your report without writing it: "Critique my next-turn report against this rubric. Do not
rewrite it."

## A worked next turn

This report scores 2 on every criterion. It takes Exercise 3.3 one turn further. Every number in it comes from the
code it shows.

**1. Exercise and key idea.** Exercise 3.3, centered differences for $`q(p) = \sin(p^2)`$. Key idea I6: a
finite-difference estimate trades truncation error against rounding error.

**2. Before the check.** I predicted the minimum error near $`h = 10^{-8}`$, because I remembered
$`\sqrt{\varepsilon_{\text{mach}}}`$ as the best step. My table put the minimum at $`10^{-6}`$, as the open solution
does. My mistake: $`\sqrt{\varepsilon_{\text{mach}}}`$ is the forward-difference step, equation (3.8). A centered
difference balances an $`h^2`$ error against an $`\varepsilon_{\text{mach}}/h`$ error, which gives
$`\varepsilon_{\text{mach}}^{1/3}`$, equation (3.9).

**3. The question.** At $`p^* = \sqrt{\pi}`$, $`q(p^*) = 0`$. Where is the best step now? The move is *where does it
break?* The balance of the truncation error (3.6) with the rounding error (3.7) gives
$`h^* = (3\varepsilon_{\text{mach}}|q|/|q'''|)^{1/3}`$, and (3.7) assumes the rounding error is proportional to $`|q|`$.
At a zero of $`q`$ that assumption is tested hardest.

**4. Prediction** (written before running the code). With $`q(p^*) \approx 6\times10^{-16}`$ in double precision and
$`|q'''(p^*)| = 44.5`$, the balance gives $`h^* \approx 2\times10^{-11}`$. I expected the minimum to move down by four or
five decades, with a smaller minimum error. Confidence: moderate.

**5. Evidence.**

```python
import math
p = math.sqrt(math.pi)                 # q(p*) is zero up to rounding
q = lambda x: math.sin(x * x)
dq = 2 * p * math.cos(p * p)           # exact derivative
for k in range(1, 15):
    h = 10.0 ** -k
    err = abs((q(p + h) - q(p - h)) / (2 * h) - dq)
    print(f"1e-{k:02d}  {err:.2e}")
```

| $`h`$ | error |
|---|---|
| $`10^{-1}`$ | $`7.4\times10^{-2}`$ |
| $`10^{-3}`$ | $`7.4\times10^{-6}`$ |
| $`10^{-5}`$ | $`7.3\times10^{-10}`$ |
| $`10^{-6}`$ | $`2.2\times10^{-10}`$ |
| $`10^{-7}`$ | $`1.1\times10^{-9}`$ |
| $`10^{-8}`$ | $`2.3\times10^{-8}`$ |
| $`10^{-10}`$ | $`1.1\times10^{-6}`$ |
| $`10^{-12}`$ | $`2.6\times10^{-4}`$ |
| $`10^{-14}`$ | $`7.8\times10^{-3}`$ |

The minimum is at $`h = 10^{-6}`$, as at $`p^* = 1.3`$. It did not move.

**6. Second check.** I fitted both branches of my own table, without the tutor. On the right branch, the error at
$`h = 10^{-3}`$ divided by $`h^2`$ is $`7.42`$, which matches $`|q'''(p^*)|/6 = 7.42`$ from my hand derivative
$`q''' = -12p\sin p^2 - 8p^3\cos p^2`$. On the left branch, the errors from $`h = 10^{-10}`$ to $`10^{-14}`$ fit
$`C/h`$ with $`C \approx 1.5\times10^{-16}`$. Minimizing $`7.42h^2 + C/h`$ gives
$`h = (C/(2\times 7.42))^{1/3} \approx 2.2\times10^{-6}`$, inside the decade where I measured the minimum.

**7. What it showed.** The rounding error that matters is the one in the computed values $`q(p^* \pm h)`$. Equation
(3.7) writes it as $`\varepsilon_{\text{mach}}|q|`$, about $`1.3\times10^{-31}`$ here, but my fit shows $`C`$ about
$`10^{15}`$ times larger. The rounding comes from forming $`p \pm h`$ and its square, carried through the slope of
$`\sin`$, not from the size of $`q`$. So the balance built on $`|q|`$ fails at a zero of $`q`$, while the rule of thumb
(3.9), which scales with $`|p^*|`$, still lands about a decade from the measured minimum. What surprised me: a
function value of zero did not make the derivative easier to compute.

**8. Disclosure.**
- *Tools used:* an AI study partner, set up with the Study Partner Protocol.
- *Tool role:* I asked it once why my left branch did not move. It asked me where rounding happens when the
  computer evaluates $`\sin(p^2)`$.
- *My role:* I wrote and ran the code, built the table, and did both fits.
- *Independent verification:* the fit in part 6, done without the tutor.
- *What I can explain without AI:* why the minimum stayed near $`10^{-6}`$.

---

## Exercise 3.1

**Key idea (I6).** A finite-difference estimate trades truncation error against rounding error, so a smaller step
is not always better.

**Frame.** The exercise asks for an explanation, not a number: the two sources of error, and why they move in
opposite directions as $`h`$ shrinks. If you are stuck, reread Section 3.3.1 and find the first sentence you cannot
follow.

**Commit and try.** Before you write, sketch the error against $`h`$ on log-log axes from memory, and say how sure you
are of its shape. Then write the explanation in your own words.

**If stuck.** One hint at a time; go back to the problem after each.
1. A finite difference replaces a tangent with a secant. Which error does that cause, and how does it depend on $`h`$?
2. The computer stores $`q(p+h)`$ and $`q(p-h)`$ to about 16 digits. What happens to those digits when you subtract two
   nearly equal numbers?

The common wrong turn is to describe only one of the two sources.

**Your own check.** Compute the centered difference of $`e^p`$ at $`p = 1`$ for $`h = 10^{-2}`$, $`10^{-6}`$ and
$`10^{-10}`$. The error should fall and then rise.

**Open solution.** [Exercise 3.1](ch03_open_solutions.md#exercise-31-bloom-l2). Note where your explanation differed
and why.

**Reflect, and what it means.** Why does each error behave as it does? What would change if the arithmetic carried
32 digits instead of 16? In a sentence or two: what does this say about trusting a single finite-difference value?

**Next turn.** Choose one, or ask your own.
- *Does it hold beyond this case?* For a forward difference, which error term changes, and where should the best
  step and the smallest error now be? Test your answer on $`e^p`$ at $`p = 1`$.
- *Does it hold beyond this case?* In single precision, which carries about 7 digits, where would the centered
  optimum be for the function of Exercise 3.3?

**Return.** In one to three days, without the tutor: Exercise 3.8, mixed with this one.

## Exercise 3.2

**Key idea (I5).** Forward and adjoint methods trade cost against the number of parameters and outputs; the
problem's shape picks the method.

**Frame.** You are counting model evaluations, not entries of the Jacobian. Before part (a), say what one model
evaluation returns.

**Commit and try.** Predict each count in Table 3.1 for $`m = 15`$ and $`r = 4`$ before you look at the table's
formulas, and say which count you are least sure of.

**If stuck.** One hint at a time.
1. One run of the model returns every QOI at once. How many runs does a centered difference need for one parameter?
2. The unperturbed run is shared by every parameter. Count it once.

The common wrong turn is to write $`m \times r`$, which counts Jacobian entries instead of model runs.

> **Tutor prompt** (after your attempt). "I counted these evaluations for m = 15 and r = 4: [your numbers]. Ask me
> diagnostic questions that would help me find where my count goes wrong. Do not give me the counts."

**Your own check.** Take $`m = 2`$ and $`r = 3`$. Write out every parameter vector a centered difference evaluates, and
count them.

**Open solution.** [Exercise 3.2](ch03_open_solutions.md#exercise-32-bloom-l3).

**Reflect, and what it means.** Why does the count ignore $`r`$? What would change if each QOI needed its own model
run, for example a different scenario? In a sentence or two: what decides which method is cheapest?

**Next turn.** Choose one, or ask your own.
- *Does it run the other way?* With a three-hour budget at 30 seconds per evaluation, what is the largest $`m`$ each
  method in Table 3.1 can handle?
- *Where does it break?* For which shapes, in $`m`$ and $`r`$, is the adjoint not the cheapest choice in Table 3.1?

**Return.** In one to three days, without the tutor: Exercises 3.6 and 3.7, mixed with this one.

## Exercise 3.3

**Key idea (I6).** A finite-difference estimate trades truncation error against rounding error, so a smaller step
is not always better.

**Frame.** Fourteen steps, one error each, one plot, and one comparison with equation (3.9). Before you code, write
the exact derivative and its value at $`p^* = 1.3`$.

**Commit and try.** Predict the slope of each branch of the plot and the decade of the minimum, and say how sure you
are. Then run it.

**If stuck.** One hint at a time.
1. Write each error as a formula in $`h`$: one from Taylor's theorem, one from rounding.
2. A power law is a straight line on log-log axes. What slope does $`h^2`$ give? What slope does $`1/h`$ give?

The common wrong turn is to expect the error to keep falling as $`h`$ shrinks.

> **Tutor prompt** (after your attempt). "My error plot does not look like a U: [describe it]. Ask me diagnostic
> questions that would help me find the problem in my code. Do not fix the code."

**Your own check.** On the right branch the error should be close to $`h^2|q'''(p^*)|/6`$. Compute $`q'''`$ by hand and
compare with your error at $`h = 10^{-3}`$.

**Open solution.** [Exercise 3.3](ch03_open_solutions.md#exercise-33-bloom-l3). The minimum is near $`h = 10^{-6}`$.

**Reflect, and what it means.** Why is each slope what it is? What would change if $`q`$ were computed to only 8
digits? In a sentence or two: what sets the best step?

**Next turn.** Choose one, or ask your own. The first is worked in full above, so choose another for your own report.
- *Where does it break?* At $`p^* = \sqrt{\pi}`$, where $`q = 0`$, where is the best step? (Worked above.)
- *Does it hold beyond this case?* Repeat with the fourth-order formula (3.4). Predict the slope of the truncation
  branch, the best step, and the smallest error before you run it.
- *Does it run the other way?* Read the machine precision off the left branch of your plot. How close does it come
  to $`2.2\times10^{-16}`$?

**Return.** In one to three days, without the tutor: Exercises 3.1 and 3.8, mixed with this one.

## Exercise 3.4

**Key idea (I3).** Local SA is a linearization, with all the limitations that implies.

**Frame.** Three parts: second derivatives along each axis, cross derivatives, then a Taylor estimate. For part
(c), use the book's nominal values $`(c^*, \beta^*, \tau_R^*) = (5, 0.06, 7)`$, so $`\mathcal{R}_0^* = 2.1`$.

**Commit and try.** Before part (c), predict whether the first-order estimate will be too high or too low, and by
roughly how much.

**If stuck.** One hint at a time.
1. $`\mathcal{R}_0 = c\beta\tau_R`$ is linear in each variable when the others are fixed. Differentiate twice in $`c`$:
   what is left?
2. The second-order Taylor term for two variables is
   $`\tfrac12(f_{cc}\,\delta c^2 + 2f_{c\beta}\,\delta c\,\delta\beta + f_{\beta\beta}\,\delta\beta^2)`$. Which terms
   survive?

The common wrong turn is to say the whole Hessian is zero. Only its diagonal is.

**Your own check.** Compute the exact change $`(1.1\cdot1.1 - 1)\,\mathcal{R}_0^*`$ directly and compare it with your
Taylor sum.

**Open solution.** [Exercise 3.4](ch03_open_solutions.md#exercise-34-bloom-l3).

**Reflect, and what it means.** Why is the second-order estimate exact here? What would change if
$`\mathcal{R}_0`$ carried a square root? In a sentence or two: what does a first-order index miss when two parameters
move together?

**Next turn.** Choose one, or ask your own.
- *Can you sharpen it?* Raise all three parameters by 10%. Predict the size of the first-, second- and third-order
  terms before you compute them.
- *Where does it break?* Raise $`c`$ by 10% and lower $`\beta`$ by 10%. What does the first-order estimate say, and what
  actually happens?
- *Does it hold beyond this case?* For $`\mathcal{R}_0 = \sqrt{c\beta\tau_R}`$, are the pure second derivatives still
  zero?

**Return.** In one to three days, without the tutor: Exercises 3.5 and 3.10, mixed with this one.

## Exercise 3.5

**Key idea (I4).** A sensitivity index describes a model, not the world.

**Frame.** Two indices for the same parameter: the standard one, and one that lets $`\beta`$ move with $`c`$. Before
part (b), write in your own words what "when $`c`$ increases by 10%, $`\beta`$ tends to increase by 6%" means as a rate.

**Commit and try.** Predict which index is larger, and say why, before you compute either.

**If stuck.** One hint at a time.
1. Use the log-derivative form: $`\Upsilon^{\mathcal{R}_0}_{c} = \partial \ln\mathcal{R}_0/\partial \ln c`$.
2. The coupling $`\omega_{c\beta}`$ in equation (3.13) is the percent change in $`\beta`$ per percent change in $`c`$.

The common wrong turn is to use a correlation coefficient as the coupling. The coupling is a slope.

> **Tutor prompt** (if the idea will not come into focus). "Explain the total-derivative sensitivity index three
> ways: first with an everyday analogy, then at the level of someone taking this course, then one step more
> advanced so I can see where it leads."

**Your own check.** Raise $`c`$ by 1% and $`\beta`$ by 0.6% in $`\mathcal{R}_0 = c\beta\tau_R`$ and compute the relative
change in $`\mathcal{R}_0`$ directly. It should be close to your total-derivative index, in percent.

**Open solution.** [Exercise 3.5](ch03_open_solutions.md#exercise-35-bloom-l4).

**Reflect, and what it means.** Why does the correlation change the answer? What would change if the correlation
came from a shared driver, such as crowding, rather than from $`c`$ pulling $`\beta`$? In a sentence or two: what does
the 16% depend on that the model alone cannot tell you?

**Next turn.** Choose one, or ask your own.
- *Does it run the other way?* Suppose $`\beta`$ tends to fall 6% when $`c`$ rises 10%. What is the total-derivative
  index now, and what does it mean for the policy maker?
- *Where does it break?* For a 50% cut in $`c`$, how far off is the first-order forecast? Does the answer depend on how
  you write the coupling?
- *Can you sharpen it?* What evidence would tell a causal coupling from a shared driver?

**Return.** In one to three days, without the tutor: Exercises 3.6 and 3.8, mixed with this one.

## Exercise 3.6

**Key idea (I1).** The sensitivity index is a normalized derivative.

**Frame.** A model you did not write, with six parameters. Part (a) is a count, part (b) asks what you need to know
before trusting the numbers, and part (c) asks what to do about one correlation.

**Commit and try.** Before part (b), list what you would ask the colleague, and star the item you think matters most.

**If stuck.** One hint at a time.
1. The index is $`\Upsilon^{q}_{p} = \partial \ln q/\partial \ln p`$. What happens to $`\ln p`$ if a parameter is replaced
   by its reciprocal?
2. Is the correlation of 0.78 above the chapter's flag?

The common wrong turn in part (b) is to answer "the sign" without saying why the parameterization decides it.

**Your own check.** For $`\mathcal{R}_0 = c\beta/\gamma`$, compute the index with respect to $`\gamma`$ and with respect
to $`\tau = 1/\gamma`$, numerically, with a centered difference.

**Open solution.** [Exercise 3.6](ch03_open_solutions.md#exercise-36-bloom-l4).

**Reflect, and what it means.** Why does a rate and its duration give indices of opposite sign? What would change if
the duration were $`1/(\gamma + \mu)`$? In a sentence or two: what must a report say so that a reader can interpret an
index?

**Next turn.** Choose one, or ask your own.
- *Does it run the other way?* Show that the index with respect to $`1/p`$ is minus the index with respect to $`p`$, for
  any model.
- *Does it hold beyond this case?* For $`\mathcal{R}_0 = c\beta/(\gamma + \mu)`$, is the index with respect to
  $`\tau = 1/(\gamma+\mu)`$ still minus the index with respect to $`\gamma`$?
- *Where does it break?* What does the index report for a parameter whose nominal value is zero, and what would you
  report instead?

**Return.** In one to three days, without the tutor: Exercises 3.2 and 3.5, mixed with this one.

## Exercise 3.7

**Key idea (I5).** Forward and adjoint methods trade cost against the number of parameters and outputs; the
problem's shape picks the method.

**Frame.** A design, not a calculation: six decisions for a real study. Before you start, list the six parts and the
section of the chapter that bears on each.

**Commit and try.** Before you design anything, estimate the total computing time to the nearest hour, and say how
sure you are.

**If stuck.** One hint at a time.
1. Start from Table 3.1. Which counts depend on the number of QOIs?
2. A step-size check reruns the Jacobian at other steps. Which run can those reruns share with the first?

The common wrong turn is to count the three QOIs as extra evaluations.

> **Tutor prompt** (after you have a full draft). "Here is my study design. What is its weakest part? Do not rewrite
> it."

**Your own check.** List every model run your design makes, including the step-size check, and count them.

**Open solution.** [Exercise 3.7](ch03_open_solutions.md#exercise-37-bloom-l5).

**Reflect, and what it means.** Why does each check catch a different mistake? What would change if the agency
asked for the result in one hour? In a sentence or two: what makes a sensitivity study trustworthy to someone who
cannot rerun it?

**Next turn.** Choose one, or ask your own.
- *Where does it break?* Each evaluation takes 4 hours, not 4 minutes. Which parts of your design survive?
- *Does it run the other way?* The budget is 2 hours. Design the best study that fits.
- *Can you sharpen it?* Replace "agree to 3 significant figures" with a check based on the error indicator of
  Section 3.2.4.

**Return.** In one to three days, without the tutor: Exercises 3.2 and 3.9, mixed with this one.

## Exercise 3.8

**Key idea (I8).** A result someone else computed is checked for the question it answers and what it assumes.

**Frame.** An audit. The colleague's reasoning is correct as far as it goes; your job is to find where it stops.
Before part (b), say which error the colleague left out.

**Commit and try.** Before you compute anything, guess how many correct digits a forward difference keeps at
$`h = 10^{-12}`$, and say how sure you are.

**If stuck.** One hint at a time.
1. The rounding error of a forward difference is of order $`\varepsilon_{\text{mach}}/h`$. Evaluate it.
2. Equation (3.8) gives the best forward step. How far below it is $`10^{-12}`$?

The common wrong turn is to say that roundoff exists without estimating how large it is.

**Your own check.** Reproduce the colleague's mistake: take the forward difference of $`e^p`$ at $`p = 1`$ with
$`h = 10^{-12}`$, and count the correct digits.

**Open solution.** [Exercise 3.8](ch03_open_solutions.md#exercise-38-bloom-l4).

**Reflect, and what it means.** Why does nothing in the reported indices look wrong? What would change if the two
correlated parameters were reparameterized first? In a sentence or two: what should an audit of someone else's
sensitivity result always check?

**Next turn.** Choose one, or ask your own.
- *Can you sharpen it?* The model's output is accurate to only about 9 digits, because of a solver tolerance. Where is
  the best forward step now, and how many digits survive there?
- *Does it hold beyond this case?* Would a centered difference at $`h = 10^{-12}`$ have rescued the colleague?
- *Where does it break?* The model contains an if-statement that switches near $`p^*`$. What does the U-curve show?

**Return.** In one to three days, without the tutor: Exercises 3.1 and 3.9, mixed with this one.

## Exercise 3.9

**Key idea (I6).** A finite-difference estimate trades truncation error against rounding error, so a smaller step
is not always better.

**Frame.** A published claim to test: several indices are exactly zero at $`h = 10^{-12}`$. Decide what produced the
zeros, then how to tell a real zero from an artifact.

**Commit and try.** Predict whether a true index of $`10^{-5}`$ can come out as an exact zero at $`h = 10^{-12}`$, and
say how sure you are.

**If stuck.** One hint at a time.
1. Two doubles near $`q`$ are about $`\varepsilon_{\text{mach}}|q|`$ apart. Compare that spacing with the true change
   $`q(p+h) - q(p-h)`$.
2. If the two outputs round to the same double, what does their difference equal?

The common wrong turn is to say "the step is too small" without the calculation.

**Your own check.** Take $`q = 1 + 10^{-6}p`$ at $`p = 1`$. Compute the centered difference at $`h = 10^{-12}`$ and at
$`h = 10^{-5}`$.

**Open solution.** [Exercise 3.9](ch03_open_solutions.md#exercise-39-bloom-l6).

**Reflect, and what it means.** Why does a small index vanish rather than look noisy? What would change in
quadruple precision? In a sentence or two: when can you trust a reported zero?

**Next turn.** Choose one, or ask your own.
- *Does it run the other way?* For $`q = 1 + ap`$ at $`p = 1`$, what is the largest $`a`$ that still gives an exact zero
  at $`h = 10^{-12}`$?
- *Can you sharpen it?* What is the smallest index a centered difference can resolve at the step of equation (3.9)?
- *Where does it break?* What happens to the index itself when $`q^*`$ is close to zero?

**Return.** In one to three days, without the tutor: Exercises 3.3 and 3.8, mixed with this one.

## Exercise 3.10

**Key idea (I6).** The complex step and algorithmic differentiation avoid the trade between truncation and rounding
error.

**Frame.** Two estimates of one derivative, over twenty decades of $`h`$, then a bug that prints a wrong answer
without complaint. Before part (b), write the complex-step formula (3.10) from memory.

**Commit and try.** Predict where the forward difference is most accurate and how many digits it keeps there, and
whether the complex-step error forms a U. Say how sure you are.

**If stuck.** One hint at a time.
1. The complex step has no subtraction. What does that remove?
2. In Python, `A(r + 1j*h).imag / h` evaluates the complex step.
3. For part (d), follow the imaginary part through each operation. Where does it vanish?

The common wrong turn is to read the flat complex-step floor as a minimum, as if a smaller $`h`$ would do worse.

**Your own check.** Check your hand derivative in part (a) against a centered difference with $`h = 10^{-5}r`$.

**Open solution.** [Exercise 3.10](ch03_open_solutions.md#exercise-310-bloom-l3).

**Reflect, and what it means.** Why does the complex step reach about fifteen digits and stay there? What would
change if the code took a real part somewhere? In a sentence or two: what does a derivative tool need from the code
it differentiates?

**Next turn.** Choose one, or ask your own.
- *Where does it break?* Find another common operation that silently drops the imaginary part, and show its effect
  on $`\partial A/\partial r`$.
- *Does it hold beyond this case?* How small can $`h`$ be before the complex step itself fails?

**Return.** In one to three days, without the tutor: Exercises 3.3 and 3.8, mixed with this one.
