---
title: For instructors
permalink: /instructors/
---

# For instructors

A solutions manual tells a teacher how to solve a problem. A teacher's guide should also help the teacher decide
what to ask next. Ours is written on the assumption that students may see every solution in it. A teacher still
needs a checked answer, but the guide earns its place by showing how to use a problem to teach.

## What a teacher's guide entry gives

For each important problem, four things:

1. **What we want students to understand.**
2. **What to ask before they calculate.**
3. **What a plausible wrong answer reveals.**
4. **A follow-up that shows whether their understanding has changed.**

Where it helps a teacher make one of those moves, an entry adds an extra problem, an outside resource, a physical
prop, or an AI visualization.

## A sample entry

**The model.** $`q = p_2 + 2p_1p_3^2`$. Students already have the formula and all three partial derivatives,
including $`\partial q/\partial p_3 = 4p_1p_3`$.

**What we want students to understand.** A derivative describes the response near one point. Equal steps in an
input need not give equal changes in the output.

**What to ask before they calculate.** "With the other inputs fixed, which has the larger effect on $`q`$:
increasing $`p_3`$ from 0.1 to 0.2, or from 0.8 to 0.9? Why?"

**What a plausible wrong answer reveals.** "The same, because both changes are 0.1." The student is reading the
size of the step, not the slope where it is taken. With $`p_1 = 1`$ the two rises are 0.06 and 0.34.

**An AI visualization.** With $`p_1 = 1`$, students ask an AI to plot $`q`$ against $`p_3`$ and mark the two rises.
The prediction they made first gives the plot a purpose.

**The follow-up.** Close the plot and ask: "Where would you put an interval of width 0.1 to produce the smallest
rise on $`[0, 1]`$?" The answer is $`[0, 0.1]`$, a rise of 0.02, because the slope $`4p_1p_3`$ grows with
$`p_3`$. The answer lets the teacher hear what the student learned from the plot.

## Testing the format

The question we want to test with instructors is the level of detail. Can you glance at an entry, recognize the
difficulty a student is having, and find a good next question while the discussion is still alive? If you try an
entry in class, please tell us how it went, through a [question or suggestion](https://github.com/machyman/arriola2026sa/issues/new/choose).

## Available now

| Material | What it is |
|---|---|
| [The solutions manual](../docs/solutions_manual_v1_28_0.pdf) | A worked solution to every exercise (draft v1_28_0) |
| [Chapter 3 student guide](../students/ch03_student_guide.md) | What students see for each exercise, and the next-turn report with its rubric |
| [Chapter 3 open solutions](../students/ch03_open_solutions.md) | All ten Chapter 3 solutions, every number checked |
| [The notebooks](../software/) | One Python notebook per chapter, for computing in class or as homework |

The teacher's guide will follow, starting with Chapter 3.
