# Chapter 3. Computing Sensitivity in Practice: open solutions

*Foundations of Sensitivity Analysis: From Local to Global Sensitivity*, by Leon M. Arriola and James M. Hyman.
Open solutions to the ten exercises of Chapter 3, from the solutions manual of the v1_33_0 Draft. Chapter, section,
equation and table numbers are those of the book's PDF edition.

**How to use these solutions.** They are open by design. Use each one after your own attempt and your own check,
not before: write down a prediction or a method, make a real attempt, check it a second way without the solution,
and only then compare. Note where your attempt differed from the solution and why. Then take the exercise one turn
further with a question of your own. The [student guide](ch03_student_guide.md) sets out these steps for every
exercise.

**How the solutions were checked.** Every number in these solutions was recomputed independently, or checked
against the book's text, before release: 102 checks, 0 failures. The 81 recomputations in
`checks/verify_ch03.py` need only Python and NumPy; its output is `checks/verify_ch03.out`. A remaining error is ours;
please report it.

**License.** Released under the MIT License, as the book's text and the companion code are.

---

# Chapter summary: Computing Sensitivity in Practice

**The sensitivity Jacobian.** The complete local SA of a model with $`m`$ POIs and $`r`$ QOIs is an $`r\times m`$ matrix $`S_{ki} = \Upsilon^{q_k}_{p_i}`$. Each entry is the normalized derivative of one QOI with respect to one POI. Computing this matrix efficiently is the central computational challenge of SA.

**Centered finite differences.** The standard finite-difference approximation is

```math
\Upsilon^{q}_{p} \approx \frac{p}{q}\cdot\frac{q(p+h) - q(p-h)}{2h},
```

with error $`O(h^2)`$ from truncation and $`O(\varepsilon_\text{mach}/h)`$ from rounding. The optimal $`h`$ balances these two: $`h_\text{opt} \sim (\varepsilon_\text{mach}|q|/|q'''|)^{1/3}`$. In practice, use the formula, in the rough form $`h \approx 6\times10^{-6}|p^*|`$, to pick $`h`$, and use the error indicator to check the step, not to choose it.

**ODE solver tolerance rule.** Before computing finite-difference sensitivities for a model that calls an ODE solver internally, tighten the relative tolerance well below the relative step $`h/|p^*|`$. A practical default: `RelTol = AbsTol = 1e-8` whenever SA is the goal.

**Correlated POIs.** *Structural redundancy*: the POIs enter the model only together ($`c`$ and $`\beta`$ appear only as $`c\beta`$ in the SIR model); this is a property of the model’s form, not a correlation, so reparameterize and use the product as one POI. *Empirical correlation*: the POIs are correlated in the data; use the total-derivative SI, equation (3.13), and state its causal assumption. *Constraint correlation*: a requirement links the POIs; use the same equation with the coupling the constraint fixes. Data reveal only empirical correlation. In each case, adding or ranking the one-at-a-time indices can mislead. Diagnose first with the Pearson correlation matrix of the POIs: $`|\operatorname{corr}(p_i,p_j)| > 0.5`$ warrants attention.

**Watch out:** The U-curve is a diagnostic, not a guarantee. If the curve has no flat region and no U, first widen the range of $`h`$ and tighten the solver tolerances: the steps tried may all lie on one side of the minimum. A curve that still forms no U may mean that rounding never shows at the steps tried, or that the output is non-smooth in $`p`$ near $`p^*`$: check for a branch, or for forward and backward quotients that disagree. Finite differences can converge without a visible U. Check for discontinuities (if statements, lookup tables) before trusting any FD result.

**Statistics and ML bridge.** The U-curve (optimal step-size plot) is the finite-difference analog of the bias-variance tradeoff in machine learning: large $`h`$ gives high bias (truncation error), small $`h`$ gives high variance (roundoff amplification). The optimal step size minimizes total error, just as the optimal model complexity minimizes test error. The VIF (variance inflation factor) in regression is the direct analog of the reparameterization condition number: $`\text{VIF}_j > 10`$ signals the same collinearity that makes SA unreliable in correlated-parameter models.

## Exercise 3.1 *(Bloom L2)*

> **Exercise.** Explain in your own words why making the step size $`h`$ smaller does not always improve the accuracy of a finite-difference sensitivity estimate. Describe the two sources of error and explain why they act in opposite directions as $`h`$ changes.

**Solution.**

There are two opposing sources of error in a finite-difference estimate. As $`h`$ decreases, one gets better but the other gets worse.

**Truncation error** arises because a finite difference approximates a derivative by a secant line. For centered differences, this error is proportional to $`h^2`$: smaller $`h`$ gives a better approximation. So truncation error *decreases* as $`h`$ decreases.

**Roundoff error** arises because a computer stores numbers with finite precision (about 16 significant digits in double precision). When $`h`$ is very small, $`q(p+h)`$ and $`q(p-h)`$ are nearly equal, and subtracting two nearly equal numbers destroys most of the significant digits; a phenomenon called catastrophic cancellation. Roundoff error is proportional to $`\varepsilon_{\text{mach}}/h`$ for centered differences, so it *increases* as $`h`$ decreases.

The total error is the sum of both contributions, forming a U-curve (or “hockey stick” on log-log axes): the optimal $`h`$ occurs where truncation and roundoff errors are equal, which for centered differences is approximately $`h^* \approx \varepsilon_{\text{mach}}^{1/3}\,|p^*| \approx 6\times 10^{-6}\,|p^*|`$ in double precision.

*Checking your answer:* Students often describe only one of the two sources. A complete answer requires both, with correct qualitative behavior (one decreasing, one increasing with $`h`$).

**When to use finite differences in 2026.** The 2026 question is: when should you use FD rather than automatic differentiation (AD, Chapter 7) or analytic FSE (Chapters 4–6)? *Use FD when*: (1) the model is a black-box simulator without source-code access (compiled Fortran/C, commercial solver); (2) the analytic Jacobian is intractable or error-prone to derive manually; or (3) you need a method-independent cross-check (FD always works as a verifier, even when you also have the adjoint). *Use AD or FSE when* you have source-code access, because they provide gradients free of step-size error (accurate to rounding or the solver tolerance) at comparable cost. The U-curve analysis in this chapter is the first step in diagnosing whether your FD computation is in the reliable regime.

## Exercise 3.2 *(Bloom L3)*

> **Exercise.** A model has $`m = 15`$ POIs and $`r = 4`$ QOIs.
>
> **(a)** Fill in Table 3.1 for this model: how many model evaluations does each method require?
>
> **(b)** If each evaluation takes 30 seconds, how long does the centered-difference Jacobian take?
>
> **(c)** At what point (in terms of $`m`$ and evaluation time) would the adjoint method of Chapters 5 and 6 be strictly necessary?

**Solution.**

The central insight: model evaluation count depends on $`m`$ alone, not on $`r`$, because all QOIs are extracted simultaneously from the same perturbed model run.

**(a)** For $`m = 15`$ POIs, $`r = 4`$ QOIs:

| Method                                                | Formula  | Evaluations  |
|:------------------------------------------------------|:--------:|:------------:|
| Forward difference                                    | $`m + 1`$  |     $`16`$     |
| Centered difference                                   | $`2m + 1`$ |     $`31`$     |
| Fourth-order FD                                       | $`4m + 1`$ |     $`61`$     |
| Complex step                                          |   $`m`$    | $`15`$ complex |
| Analytic FSE                                          | $`m + 1`$  | $`16`$ solves  |
| Adjoint ($`r = 4`$ QOIs) | $`r + 1`$  |  $`5`$ solves  |

The finite-difference and FSE counts are the same regardless of $`r`$; only the adjoint count grows with $`r`$. Each finite-difference method evaluates the model at the same set of perturbed parameter vectors, and all $`r`$ QOIs are extracted from each evaluation simultaneously. Adding QOIs costs no additional model evaluations.

**(b)** Centered-difference Jacobian: $`31`$ evaluations at $`30`$ seconds each $`= 930`$ seconds $`\approx 15.5`$ minutes. At this cost, the full sensitivity Jacobian is a practical afternoon calculation on a laptop, but scaling to $`m = 100`$ would require roughly $`201 \times 30 = 6030`$ seconds ($`\sim`$100 minutes) at the same evaluation cost.

**(c)** The adjoint approach (Chapter 6) reduces cost to one forward solve plus one backward solve per QOI, so $`r + 1`$ evaluations in all, in this case $`5`$. The backward solves are already counted in that total; each costs about as much as one forward solve. The adjoint is strictly necessary when $`m`$ is so large that even the centered-difference cost $`2m+1`$ is prohibitive. As a practical threshold: when $`(2m + 1)\,t_{\text{eval}}`$ exceeds your computation budget (e.g., more than a few hours on a laptop), use the adjoint. For $`t_{\text{eval}} = 30`$ s, this occurs at roughly $`m > 180`$ (when centered FD would take $`(2\times180+1)\times30\approx3`$ hours).

*Checking your answer:* The key insight for part (a): the number of evaluations depends only on $`m`$, not $`r`$. Students who write $`m \times r`$ evaluations are confusing the Jacobian dimension with the evaluation count. A complete answer states that the count scales with $`m`$ alone and gives the number; at minimum, a correct count for the stated $`m`$. The Jacobian is assembled from the $`2m+1`$ evaluations by extracting all $`r`$ outputs from each run.

## Exercise 3.3 *(Bloom L3)*

> **Exercise.** For the function $`q(p) = \sin(p^2)`$ at $`p^* = 1.3`$, compute $`\partial q/\partial p`$ using centered differences for $`h \in \{10^{-1}, 10^{-2}, \ldots, 10^{-14}\}`$. Compare each estimate to the exact value $`q'(p) = 2p\cos(p^2)`$. Plot error vs. $`h`$ on log-log axes and identify the optimal $`h`$. Does it agree with the formula in equation (3.9)?

**Solution.**

**Setup.** Let $`q(p) = \sin(p^2)`$ at $`p^* = 1.3`$. Exact derivative: $`q'(p^*) = 2p^*\cos((p^*)^2) = 2(1.3)\cos(1.69)`$. Since $`\cos(1.69) \approx -0.1189`$, the exact derivative is $`2(1.3)(-0.1189) \approx -0.3092`$.

**Algorithm:** 
```
# Centered finite-difference error study for q(p) = sin(p^2) at p* = 1.3
p_star   = 1.3
q(p)     = sin(p^2)             # model function
dq_exact = 2 * p_star * cos(p_star^2)   # = -0.3092

h_vals = [1e-1, 1e-2, ..., 1e-14]       # 14 step sizes

FOR each h in h_vals:
    dq_fd   = (q(p_star + h) - q(p_star - h)) / (2*h)  # centered FD
    err[h]  = |dq_fd - dq_exact|

PLOT log(h_vals) vs log(err)   # should show V-shape (U-curve)
# Right branch (large h): slope +2 (truncation ~ h^2)
# Left  branch (small h): slope -1 (roundoff ~ eps_mach / h)
```

**Expected results.** On the truncation branch the error is deterministic, $`h^2|q'''(p^*)|/6 \approx 2.23\,h^2`$ here, so those rows are reproducible. On the roundoff branch only the order of magnitude is, since the realized cancellation varies. At $`h = 10^{-12}`$ and $`10^{-14}`$ the table gives the bound $`\varepsilon_{\text{mach}}|q|/h`$; a realized error can fall a decade or more below it.

|    $`h`$     | $`\vert \text{error}\vert `$ (approximate) |               Note                |
|:----------:|:------------------------------:|:---------------------------------:|
| $`10^{-1}`$  |       $`2.2\times10^{-2}`$       |       Truncation dominates        |
| $`10^{-3}`$  |       $`2.2\times10^{-6}`$       |       Truncation dominates        |
| $`10^{-6}`$  |        $`\sim 10^{-11}`$         |           Near optimum            |
| $`10^{-8}`$  |         $`\sim 10^{-9}`$         |        Roundoff increasing        |
| $`10^{-12}`$ |   $`\lesssim 2\times10^{-4}`$    |    Roundoff dominates (bound)     |
| $`10^{-14}`$ |   $`\lesssim 2\times10^{-2}`$    | Catastrophic cancellation (bound) |

**Optimal $`h`$:** The formula gives $`h^* \approx \varepsilon_{\text{mach}}^{1/3}|p^*| \approx (2.2\times10^{-16})^{1/3}(1.3) \approx 6.1\times10^{-6}\times1.3 \approx 7.9\times10^{-6}`$. The empirical minimum of the error plot should occur at $`h \approx 10^{-5}`$ to $`10^{-6}`$, which agrees with the formula to within one decade (the precise minimum depends on the third derivative of $`q`$).

*Checking your answer:* On log-log axes with $`h`$ increasing to the right, students should observe slope $`+2`$ for $`h > h^*`$, the truncation branch where the error $`\propto h^2`$ falls as $`h`$ is reduced, and slope $`-1`$ for $`h < h^*`$, the roundoff branch where the error $`\propto 1/h`$ rises as $`h`$ is reduced further. Measured on this problem the two slopes come out at $`+2.00`$ and about $`-1`$; the roundoff branch is noisy because the realized cancellation varies. A complete answer reports both slopes with their sources, truncation and roundoff, and locates $`h^*`$ between them; at minimum, an observed $`h^*`$ consistent with the formula. The optimal $`h`$ from the formula should agree with the empirical minimum to within a factor of 3–10; larger disagreements indicate an algebra error.

## Exercise 3.4 *(Bloom L3)*

> **Exercise.** For the SIR model $`\mathcal{R}_0 = c\beta\tau_R`$:
>
> **(a)** Compute the pure second derivatives $`\partial^2 \mathcal{R}_0/\partial c^2`$, $`\partial^2 \mathcal{R}_0/\partial\beta^2`$, $`\partial^2 \mathcal{R}_0/\partial\tau_R^2`$ analytically. What do you notice?
>
> **(b)** Compute the cross derivatives $`\partial^2 \mathcal{R}_0/\partial c\,\partial\beta`$, $`\partial^2 \mathcal{R}_0/\partial c\,\partial\tau_R`$, $`\partial^2 \mathcal{R}_0/\partial\beta\,\partial\tau_R`$ analytically.
>
> **(c)** For a $`10\%`$ perturbation to $`c`$ and a simultaneous $`10\%`$ perturbation to $`\beta`$, estimate the true change in $`\mathcal{R}_0`$ using both the first-order and the full second-order Taylor approximations. How large is the correction?

**Solution.**

Let $`\mathcal{R}_0 = c\beta\tau_R`$.

**(a)** **Pure second derivatives:**

```math
\frac{\partial^2 \mathcal{R}_0}{\partial c^2} = 0, \qquad
\frac{\partial^2 \mathcal{R}_0}{\partial\beta^2} = 0, \qquad
\frac{\partial^2 \mathcal{R}_0}{\partial\tau_R^2} = 0.
```

All pure second derivatives are zero. This is because $`\mathcal{R}_0`$ is *multilinear* in $`(c,\beta,\tau_R)`$, linear in each variable separately. A function linear in $`c`$ has zero second derivative in $`c`$, regardless of how it depends on the other variables.

**(b)** **Cross derivatives:**

```math
\frac{\partial^2 \mathcal{R}_0}{\partial c\,\partial\beta} = \tau_R, \qquad
\frac{\partial^2 \mathcal{R}_0}{\partial c\,\partial\tau_R} = \beta, \qquad
\frac{\partial^2 \mathcal{R}_0}{\partial\beta\,\partial\tau_R} = c.
```

All cross derivatives are nonzero. This means that $`c`$, $`\beta`$, and $`\tau_R`$ interact: the effect of changing $`c`$ depends on the current value of $`\beta`$ (and vice versa). These interactions are exactly what Sobol indices capture and local SA misses.

**(c)** **Taylor approximation for simultaneous 10% perturbations.**

Let $`\delta c = 0.1c^*`$, $`\delta\beta = 0.1\beta^*`$, with nominal $`(c^*, \beta^*, \tau_R^*) = (5, 0.06, 7)`$, $`\mathcal{R}_0^* = 2.1`$.

*First-order approximation:*

```math
\begin{aligned}
\Delta \mathcal{R}_0^{(1)} &= \frac{\partial \mathcal{R}_0}{\partial c}\delta c + \frac{\partial \mathcal{R}_0}{\partial\beta}\delta\beta \\
&= \beta^*\tau_R^*\cdot(0.1c^*) + c^*\tau_R^*\cdot(0.1\beta^*) \\
&= 0.1\beta^*\tau_R^*c^* + 0.1c^*\tau_R^*\beta^* \\
&= 0.2c^*\beta^*\tau_R^* = 0.2 \mathcal{R}_0^* = 0.42.
\end{aligned}
```

*Second-order correction (cross term only, since pure second derivatives are zero):*

```math
\begin{aligned}
\Delta \mathcal{R}_0^{(2)} &= \frac{\partial^2 \mathcal{R}_0}{\partial c\,\partial\beta} \delta c\,\delta\beta \\
&= \tau_R^* \cdot (0.1c^*)(0.1\beta^*) \\
&= 0.01\,c^*\beta^*\tau_R^* = 0.01 \mathcal{R}_0^* = 0.021.
\end{aligned}
```

*Exact change:*

```math
\begin{aligned}
\Delta \mathcal{R}_0^{\text{exact}} &= (1.1c^*)(1.1\beta^*)\tau_R^* - c^*\beta^*\tau_R^* \\
&= (1.21-1)\mathcal{R}_0^* = 0.21\,\mathcal{R}_0^* = 0.441.
\end{aligned}
```

The second-order correction $`0.021`$ is $`\approx 5\%`$ of the exact change $`0.441`$. The first-order approximation gives $`0.42`$, an error of $`0.021`$ (the cross-derivative term). For a $`10\%`$ simultaneous perturbation, the cross-term correction is small but measurable; it grows with the perturbation (at $`50\%`$ it is $`0.25\mathcal{R}_0^*`$ against a first-order $`1.0\mathcal{R}_0^*`$). Because the pure second derivatives vanish and $`\mathcal{R}_0`$ has no $`c^2`$ or $`\beta^2`$ terms, the second-order approximation $`0.42 + 0.021 = 0.441`$ is exact here.

*Checking your answer:* The key observation from part (a): $`\mathcal{R}_0 = c\beta\tau_R`$ is perfectly linear in each variable, so a purely multiplicative model has zero pure second derivatives and nonzero cross-derivatives. Common error: students confuse “the Hessian is zero” (wrong: only the diagonal is zero) with “all second derivatives are zero”. At minimum: all three pure second derivatives stated as zero with the correct multilinearity argument. A complete answer: all three cross-derivatives computed and correctly identified as the interaction terms that Sobol indices capture but local SI misses. The distinguishing check: a student who says “the Hessian is zero because $`\mathcal{R}_0`$ is linear” has only a partial understanding; a complete answer distinguishes pure vs. cross derivatives.

## Exercise 3.5 *(Bloom L4)*

> **Exercise.** In the SIR model, suppose field data suggests that the contact rate $`c`$ and transmission probability $`\beta`$ are positively correlated: across outbreak settings, when $`c`$ increases by $`10\%`$, $`\beta`$ tends to increase by $`6\%`$.
>
> **(a)** Compute the standard sensitivity indices $`\Upsilon^{\mathcal{R}_0}_{c}`$ and $`\Upsilon^{\mathcal{R}_0}_{\beta}`$.
>
> **(b)** Using equation (3.13), compute the total-derivative SI of $`\mathcal{R}_0`$ with respect to $`c`$, accounting for the correlation.
>
> **(c)** Which is larger: the standard SI or the total-derivative SI? What does this mean for a policy maker who can reduce contact rates (through social distancing) but not transmission probability directly?

**Solution.**

**(a)** **Standard sensitivity indices.** For $`\mathcal{R}_0 = c\beta\tau_R`$, using the log-derivative form:

```math
\Upsilon^{\mathcal{R}_0}_{c} = 1, \qquad \Upsilon^{\mathcal{R}_0}_{\beta} = 1.
```

**(b)** **Total-derivative SI accounting for correlation.**

The correlation structure states: a $`10\%`$ change in $`c`$ is accompanied by a $`6\%`$ change in $`\beta`$. In the notation of equation (3.13) in the text, the coupling coefficient is $`\omega_{c\beta} = 0.06/0.10 = 0.6`$ (a $`1\%`$ change in $`c`$ induces a $`0.6\%`$ correlated change in $`\beta`$).

The total-derivative SI of $`\mathcal{R}_0`$ with respect to $`c`$, accounting for the induced change in $`\beta`$, is:

```math
\begin{aligned}
\left.\Upsilon^{\mathcal{R}_0}_{c}\right|_{\text{tot}}
&= \Upsilon^{\mathcal{R}_0}_{c}\big|_{\text{std}} + \Upsilon^{\mathcal{R}_0}_{\beta}\cdot \omega_{c\beta} \\
&= 1 + 1 \times 0.6 = 1.6.
\end{aligned}
```

**(c)** **Comparison and policy interpretation.**

The total-derivative SI ($`1.6`$) is larger than the standard SI ($`1.0`$). This means the true effect of reducing contact rates is amplified by the positive correlation with $`\beta`$: when social distancing reduces $`c`$, it also tends to reduce $`\beta`$ (fewer and shorter contacts tend to reduce both quantity and riskiness of contacts). The combined effect on $`\mathcal{R}_0`$ is $`60\%`$ larger than the standard SI would suggest, provided the coupling is causal.

For a policy maker: if reducing $`c`$ does pull $`\beta`$ down with it, a $`10\%`$ reduction in $`c`$ (e.g., through school closures) would reduce $`\mathcal{R}_0`$ by approximately $`16\%`$, not the $`10\%`$ predicted by the standard SI. The stem gives only an association across outbreak settings. If it comes from a shared driver, such as crowding that raises both, then a policy that lowers $`c`$ alone leaves $`\beta`$ where it was, and the standard SI ($`10\%`$) is the better forecast. Report both indices and state the causal assumption behind the $`16\%`$ (the chapter’s caution after equation (3.13)).

*Checking your answer:* The coupling coefficient $`\omega_{c\beta} = 0.6`$ is read directly from the problem statement: “when $`c`$ increases by $`10\%`$, $`\beta`$ tends to increase by $`6\%`$,” so the ratio is $`6/10 = 0.6`$. A complete answer shows where $`0.6`$ comes from before using it; at minimum, the correct coupling value with its ratio stated. A complete answer to (c) also states the causal assumption behind the total-derivative SI.

## Exercise 3.6 *(Bloom L4)*

> **Exercise.** A colleague provides you with the function `seir_model(p)` that implements a SEIR epidemic model with $`m = 6`$ parameters and returns the peak infection count as a single QOI. Each model evaluation takes approximately 0.2 seconds.
>
> **(a)** How long will it take to compute the complete sensitivity Jacobian using centered differences?
>
> **(b)** Apply the `sensitivity_jacobian` template to this model. What additional information do you need before interpreting the results? (Think about parameterization.)
>
> **(c)** You find that two of the six parameters have $`|\operatorname{corr}(p_i,p_j)| = 0.78`$. What should you do before reporting the sensitivity indices?

**Solution.**

**(a)** **Computation time for centered-difference Jacobian.**

With $`m = 6`$ POIs and $`r = 1`$ QOI(peak infections), the centered-difference Jacobian requires $`2m + 1 = 13`$ model evaluations. At $`0.2`$ seconds each: $`13 \times 0.2 = 2.6`$ seconds. Entirely feasible.

**(b)** **Applying the sensitivity Jacobian routine.**

The one-call usage (any implementation): 
```
# SENSITIVITY_JACOBIAN: compute normalized SI for all parameters
# Input:  model(p) -> q   (vectorized model function)
#         p_nom          (nominal parameter vector)
#         h_scale = 6e-6, h_min = 1e-10  (defaults; step size
#                        h_j = h_scale * max(|p_j|, h_min/h_scale))
# Output: S[i, j] = SI_{p_j}^{q_i} (r x m matrix)
#         info           (diagnostics: step sizes, U-curve flags)

S = SENSITIVITY_JACOBIAN(seir_model, p_nom)
```
 Before interpreting results, you need: (1) *parameterization*: are the 6 parameters rates or durations? Rate-parameterized models give negative SIs for recovery rates, duration-parameterized models give positive SIs for the same biological quantities. The interpretation of sign and magnitude depends on this. (2) *nominal values*: what are $`p^*`$ and $`q^* = \texttt{seir\_model}(p^*)`$? The SI is evaluated at these values; if they are far from the plausible range, the result may not be representative. (3) *units*: what does each parameter represent, and in what units, to give the SI a meaningful interpretation.

**(c)** **Response to $`|\operatorname{corr}(p_i,p_j)| = 0.78`$.**

A sample correlation of $`0.78`$ is empirical correlation; data reveal no other kind. It is above the chapter’s $`0.5`$ flag, so before reporting standard SIs: (1) check the model form separately for structural redundancy (do the two enter only as a product or ratio, as $`c`$ and $`\beta`$ do?) and reparameterize if so; (2) ask whether a constraint links them; (3) for empirical coupling, estimate $`\omega_{ij}`$, the slope of $`\Delta p_j/p_j`$ on $`\Delta p_i/p_i`$ (not the correlation itself), and compute total-derivative SIs by equation (3.13), stating the causal assumption. Report both standard and total-derivative SIs, with a note on the correlation and its source.

*Checking your answer:* Part (b) is designed to elicit “parameterization” as the critical missing information. A complete answer names parameterization and says why it changes the sign; at minimum, identifying that something beyond the SI value is needed. Students who simply say “the sign of the SI” without explaining why parameterization matters should receive a partial answer. The key point: `seir_model(p)` is a black box, and you need domain knowledge to interpret the direction and magnitude of the indices. Part (c) previews the identifiability material from the structural identifiability section of Chapter 3.

## Exercise 3.7 *(Bloom L5)*

> **Exercise.** A government agency funds you to perform SA on a dengue fever transmission model with 9 parameters and 3 QOIs (peak infections, total deaths, days until outbreak peak). Each model evaluation takes 4 minutes.
>
> Design the complete computational SA study. Your design should specify:
>
> **(a)** Which finite-difference method you will use and why.
>
> **(b)** The total computation time.
>
> **(c)** How you will choose the step size for each parameter.
>
> **(d)** What checks you will run before reporting any results.
>
> **(e)** How you will present the results to a non-technical audience.
>
> **(f)** One scenario in which the standard SA would give misleading results, and what you would do instead.

**Solution.**

**Design for dengue SA study: 9 parameters, 3 QOIs, 4 min/evaluation.**

**(a)** **Method: centered differences.**

Centered differences are preferred over forward differences because the second-order accuracy ($`O(h^2)`$ vs $`O(h)`$) justifies the $`2\times`$ cost. With 9 parameters and 4 minutes per evaluation, the centered-difference Jacobian costs $`2(9)+1 = 19`$ evaluations $`\times`$ 4 min $`=`$ 76 minutes. Forward differences cost $`(9+1) = 10`$ evaluations $`\times`$ 4 min $`= 40`$ minutes, saving $`76 - 40 = \mathbf{36}`$ minutes, but introduce $`O(h)`$ truncation error, which may matter if any SIs are near zero.

**(b)** **Total computation time.**

Centered-difference Jacobian: $`(2 \times 9 + 1) \times 4 = 76`$ minutes for all 3 QOIs simultaneously. The 3 QOIs add no extra evaluations. One Jacobian: **76 minutes.** The step-size check of part (c) runs the Jacobian again at $`h_j/10`$ and $`10h_j`$, adding $`2 \times 18 = 36`$ evaluations (144 minutes). The design as a whole needs $`55`$ evaluations, about **220 minutes**.

**(c)** **Step-size selection.**

For each parameter $`p_j`$, use $`h_j = 6\times10^{-6}\,|p_j^*|`$ (equation (3.9) in the text). Apply the U-curve check: run the Jacobian at three step sizes $`h_j/10`$, $`h_j`$, $`10h_j`$ and verify that the SI values at all three agree to 3 significant figures. Agreement of $`h_j`$ with $`10h_j`$ shows that truncation error is small; agreement of $`h_j`$ with $`h_j/10`$ shows that roundoff is not yet dominating. If not, adjust.

**(d)** **Pre-reporting checks.**

1.  *Analytic verification*: Compute the indices of $`\mathcal{R}_0`$ analytically from the model’s own $`\mathcal{R}_0`$ formula, add $`\mathcal{R}_0`$ as an extra output, and verify that the code gives the same values within $`10^{-5}`$. (In a vector-host dengue model $`\mathcal{R}_0`$ often carries a square root, so these indices need not equal 1.)

2.  *Sum check (Euler’s theorem)*: For a function $`q`$ that is homogeneous of degree $`d`$ in its parameters (i.e., scaling all parameters by $`\lambda`$ scales $`q`$ by $`\lambda^d`$), Euler’s theorem gives $`\sum_j \Upsilon^{q}_{p_j} = d`$. For example, for the SIR model with $`\mathcal{R}_0 = c\beta\tau_R`$ (homogeneous degree $`d = 3`$ in $`(c,\beta,\tau_R)`$), the correct check is $`\sum_j \Upsilon^{\mathcal{R}_0}_{p_j} = 3`$. *Warning*: the sum equals 1 only if the model is degree 1 in all parameters simultaneously, which is rarely the case for epidemic reproduction numbers. Using $`\sum SI = 1`$ as a check on a degree-3 model will cause you to reject correct computations. Verify that the sum equals the degree of homogeneity of $`\mathcal{R}_0`$ in the sensitivity parameters.

3.  *Sign check*: Parameters that appear only in the numerator of $`\mathcal{R}_0`$ should have positive SI; those only in the denominator, negative. Verify signs match biological expectations.

4.  *Empirical correlation check*: Compute pairwise correlation of parameter estimates from field data. Report any $`|\operatorname{corr}(p_i,p_j)| > 0.5`$.

**(e)** **Presentation to non-technical audience.**

Use tornado plots for each QOI, with parameter names in plain language (“mean mosquito lifespan” not “$`1/\mu_v`$”). State the practical interpretation: “A 10% reduction in \[parameter\] would reduce \[QOI\] by approximately \[SI $`\times`$ 10\]%.” Highlight the top 2–3 parameters for each QOI. Report the limitation that these results apply near the nominal parameter values.

**(f)** **Scenario where standard SA gives misleading results.**

If the model exhibits a threshold ($`\mathcal{R}_0 = 1`$), and the nominal parameters place $`\mathcal{R}_0`$ just above 1, the SIs for peak infections may be very large (the epidemic is sensitive to any perturbation that crosses the threshold). A modeler might conclude that one parameter dominates all others, when in reality the large index is the genuine response near the threshold, valid only for changes too small to cross it. In this scenario, a global SA or a sensitivity analysis of $`\mathcal{R}_0`$ itself (rather than peak infections) would give more stable, interpretable results.

*Checking your answer:* A complete answer covers all six: (a) centered vs. forward with justification, (b) correct cost calculation, (c) specific step-size procedure, (d) at least two specific checks with how-to details, (e) tornado plot plus plain-language interpretation, (f) genuine threshold scenario. A common shortfall is missing the 3-QOI simultaneous extraction in part (b).

## Exercise 3.8 *(Bloom L4)*

> **Exercise.** *Audit exercise.* A colleague reports finite-difference sensitivity indices for a black-box model, computed with a forward difference at a relative step of $`h = 10^{-12}`$, and notes that this step was chosen “to make the truncation error negligible.” The model is evaluated in double precision.
>
> **(a)** The stated reasoning is correct as far as it goes. Explain why the conclusion does not follow, using the U-curve of Section 3.3.
>
> **(b)** Estimate the order of magnitude of the total error at $`h = 10^{-12}`$ for a well-scaled model, and compare it with the error at the near-optimal step.
>
> **(c)** The reported indices are finite, vary smoothly when plotted against the nominal values, and are internally consistent. Explain why none of those observations detects the problem, and state one diagnostic that would.
>
> **(d)** Two of the reported parameters are known to be strongly correlated in the calibration data. State what the one-at-a-time indices mean under that condition and what they do not.

**Solution.**

**(a)** The reasoning treats truncation error as the only error present. The total error in a finite difference is the sum of truncation error, which falls with $`h`$, and roundoff error, which grows as $`h`$ shrinks because the subtraction $`f(x+h) - f(x)`$ cancels leading digits. Driving $`h`$ down does make truncation negligible and simultaneously makes roundoff dominant. The U-curve of Section 3.3 is exactly this tradeoff, and $`h = 10^{-12}`$ sits far down its left branch.

**(b)** For a well-scaled $`f`$ in double precision, machine epsilon is $`\varepsilon \approx 2.2 \times 10^{-16}`$, and the roundoff contribution to a forward difference is of order $`\varepsilon / h`$. At $`h = 10^{-12}`$ this gives roughly $`2 \times 10^{-4}`$, so only about four significant digits of the derivative survive out of the sixteen the arithmetic carries. The forward-difference optimum is near $`h \approx \sqrt{\varepsilon} \approx 1.5 \times 10^{-8}`$, where the total error is of order $`\sqrt{\varepsilon} \approx 10^{-8}`$. The chosen step is therefore about four orders of magnitude worse than the achievable accuracy.

**(c)** Roundoff-corrupted derivatives are finite, of plausible magnitude, and reproducible for a fixed input, so they carry no visible signature. Internal consistency is likewise no evidence, since the same cancellation affects every parameter similarly. The diagnostic is the U-curve itself: recompute the index across several decades of $`h`$ and plot the result. A converged region appears as a plateau, and its absence, or an estimate that drifts as $`h`$ decreases, identifies the problem. A second useful check is to compare against a central difference or, where the model permits, an analytic or algorithmic derivative.

**(d)** A one-at-a-time index perturbs one parameter while holding the others fixed, and it answers the question of how the QOI responds to that parameter alone. When two parameters are strongly correlated in the calibration data, a perturbation of one without the other is atypical of the data, so the index remains a correct statement about the model but a poor guide to what would happen in the fitted system. It does not measure the joint effect; a joint change is predicted by weighting the indices, as in equation (3.13), not by adding them. Section 3.5 treats the correlated case, and the appropriate response is either to reparameterize into independent combinations or to perturb along the correlation structure.

*Checking your answer:* The most common incomplete answer stops at part (a) with the correct observation that roundoff exists, without quantifying it. The order-of-magnitude estimate in part (b) is what turns the observation into an audit. Part (c) is the heart of the exercise: the reason this error persists in practice is that the corrupted output looks entirely normal, and students should leave with the habit of varying $`h`$ rather than trusting a single value. Part (d) is included because a step-size audit that ignores a violated independence assumption has checked the arithmetic and missed the larger problem.

## Exercise 3.9 *(Bloom L6)*

> **Exercise.** A published sensitivity analysis reports: “All finite-difference computations used $`h = 10^{-12}`$ to ensure maximum precision. The code was run in double-precision floating-point arithmetic.”
>
> The authors report that for several parameters, the sensitivity indices are exactly zero to all reported decimal places.
>
> Identify what is most likely wrong with these results and explain your reasoning quantitatively, using the U-curve analysis from Section 3.3. What should the authors have done, and how would you determine whether the zero SI values are genuine or numerical artifacts?

**Solution.**

**What is most likely wrong:** The step size $`h = 10^{-12}`$ is far into the catastrophic cancellation regime for centered differences in double precision. Double precision has $`\varepsilon_{\text{mach}} \approx 2.2\times10^{-16}`$, and the optimal step size for centered differences is $`h^* \approx \varepsilon_{\text{mach}}^{1/3}|p^*| \approx 6\times10^{-6}|p^*|`$.

With $`h = 10^{-12}`$ and a typical parameter value $`|p^*| \sim 1`$, the roundoff error in the centered difference is approximately:

```math
\begin{aligned}
\text{roundoff error} &\approx \frac{\varepsilon_{\text{mach}}|q^*|}{h} \\
&= \frac{(2.2\times10^{-16})|q^*|}{10^{-12}} \\
&= 2.2\times10^{-4}|q^*|,
\end{aligned}
```

from equation (3.7). Meanwhile the true derivative (if SI $`\approx 1`$) is $`|q^*/p^*|`$, so the relative error in the SI is $`\sim 2.2\times10^{-4}`$. But more critically, for parameters with a genuinely small SI (say $`|\Upsilon^{q}_{p_j}| \sim 10^{-4}`$), the roundoff error completely swamps the signal. The computed SI would be dominated by numerical noise, and finite-precision floating-point arithmetic would return a value that is effectively $`10^{-4}`$ to $`10^{-3}`$ in magnitude, not zero, but not interpretable as the true SI either.

**The reported zeros are almost certainly numerical artifacts.** The most likely scenario: for a parameter with small but nonzero SI, the true change $`q(p+h) - q(p-h)`$ is smaller than the spacing of double-precision numbers near $`q`$. The two outputs can then round to the same stored double, and their difference, computed exactly, is zero.

**What the authors should have done:**

1.  Use $`h^* \approx 6\times10^{-6}|p^*|`$ for centered differences (equation (3.9) in Section 3.3 of the text).

2.  Run a U-curve check for each parameter: vary $`h`$ over $`10^{-1}`$ to $`10^{-14}`$ and plot the resulting SI vs $`h`$. An SI that is stable across several decades of $`h`$ near $`h^*`$ is reliable; one that varies wildly is not.

**Determining whether zero SIs are genuine:** For each parameter that gives SI $`= 0`$: (1) check analytically whether the parameter appears in the QOI expression at all (if absent, SI $`= 0`$ is exact); (2) repeat at $`h = 10^{-5}|p^*|`$; if the SI is still zero or $`< 10^{-6}`$, it may be genuine; (3) compare with a symbolic calculation of $`\partial q/\partial p_j`$ if the model allows it.

*Checking your answer:* A complete answer computes the roundoff error at $`h=10^{-12}`$ rather than asserting the step is too small; at minimum, naming roundoff as the mechanism. That quantitative reasoning is essential. Students who only say “the step size is too small” without the calculation should receive a partial answer. The crux: $`h = 10^{-12}`$ is 6 orders of magnitude below the optimal, making the roundoff error $`10^6`$ times larger than necessary. Reported zero SI values at this step size are meaningless.

## Exercise 3.10 *(Bloom L3)*

> **Exercise.** The present value of an annuity that pays $`P`$ per period for $`n`$ periods at interest rate $`r`$ is $`A(P, r, n) = P\,[1-(1+r)^{-n}]/r`$. Take $`P = 1000`$, $`r = 0.05`$ and $`n = 20`$.
>
> **(a)** Differentiate $`A`$ with respect to $`r`$ by hand, and evaluate $`\partial A/\partial r`$ and $`\Upsilon^{A}_{r}`$.
>
> **(b)** Estimate $`\partial A/\partial r`$ by the forward difference (3.2) and by the complex step (3.10) for $`h \in \{10^{-1}, 10^{-2}, \ldots, 10^{-20}\}`$. Plot both relative errors against $`h`$ on log-log axes.
>
> **(c)** Near which $`h`$ is the forward difference most accurate, and about how many correct digits does it give there? How small must $`h`$ be before the complex step reaches rounding level?
>
> **(d)** A colleague guards against negative rates by computing $`(1+r)^{-n}`$ as $`\exp(-n\ln|1+r|)`$. What does the complex step now return for $`\partial A/\partial r`$, and why does no error appear?

**Solution.**

**(a)** **The exact derivative.** Write $`v = (1+r)^{-n}`$, so that $`A = P(1-v)/r`$ and $`\partial v/\partial r = -n(1+r)^{-n-1}`$. The quotient rule gives

```math
\frac{\partial A}{\partial r} = \frac{P}{r^2}\Bigl[\frac{nr}{(1+r)^{n+1}} - \bigl(1 - (1+r)^{-n}\bigr)\Bigr].
```

At $`P = 1000`$, $`r = 0.05`$, $`n = 20`$: $`A = 12462.21`$, $`\partial A/\partial r = -105667.26`$, and $`\Upsilon^{A}_{r} = (r/A)\,\partial A/\partial r = -0.4240`$, the value Chapter 7 reports for the same annuity.

**(b)** **The two estimates.** 
```
A(r)   = P * (1 - (1 + r)^(-n)) / r          # P = 1000, n = 20
FOR h in 1e-1, 1e-2, ..., 1e-20:
    fwd = (A(r + h) - A(r)) / h
    cs  = imag(A(r + i*h)) / h               # one complex evaluation
    record |fwd - dA_exact|/|dA_exact| and |cs - dA_exact|/|dA_exact|
```
 On log-log axes the forward-difference error falls with slope $`+1`$ (in $`h`$) down to about $`h = 10^{-8}`$, then wanders and rises as rounding takes over; from $`h = 10^{-18}`$ on, $`r + h`$ rounds to $`r`$ and the quotient is zero, an error of exactly 1. The complex-step error falls with slope $`+2`$ and then lies flat at rounding level, of order $`10^{-15}`$, for every smaller $`h`$.

**(c)** **Reading the plot.** The forward difference is most accurate for $`h`$ between about $`10^{-10}`$ and $`10^{-8}`$, with a relative error of order $`10^{-8}`$: about eight correct digits. The forward step (3.8) predicts $`h^* \approx 1.5\times10^{-8}\cdot 0.05 = 7.5\times10^{-10}`$, inside that range. The complex step reaches rounding level once $`h \leq 10^{-8}`$, and from there on every step gives about fifteen correct digits.

**(d)** **The guarded code.** The modulus $`|1+r+ih|`$ is a real number, so $`\exp(-n\ln|1+r+ih|)`$ has no imaginary part and the derivative of $`(1+r)^{-n}`$ is lost. Only the division by $`r`$ still carries one. The complex step then returns $`-P\bigl(1-(1+r)^{-n}\bigr)/r^2 = -A/r = -249244.21`$, more than twice the true $`-105667.26`$, and its index share is $`-1`$, the contribution through $`v_3`$ in the reverse sweep of Section 7.1. Nothing fails: `abs` accepts the complex argument and returns a valid real number, so the code runs to the end and prints a wrong derivative with no warning.

*Checking your answer:* A complete answer gives the exact $`\Upsilon^{A}_{r} = -0.4240`$, a plot showing the forward-difference U and the flat complex-step floor, and in (d) names `abs` as the operation that drops the imaginary part; at minimum, (b) and (c) with the floor read correctly. The printed rounding-level errors are orders of magnitude only, since the realized rounding varies from machine to machine.
