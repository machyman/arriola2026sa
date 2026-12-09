---
title: For instructors
permalink: /instructors/
---

# For instructors

A solutions manual tells a teacher how to solve a problem. A teacher's guide should also help the teacher decide
what to ask next. Ours is written on the assumption that students may see every solution in it. A teacher still
needs a checked answer, but the guide earns its place by showing how to use a problem to teach.

The guide is open, like everything else here. It holds no test questions, only recipes for making them. Each term,
you make your own instances from the recipes and keep those to yourself.

## What a teacher's guide entry gives

For each core exercise, nine parts:

1. **Key idea and goal.** What we want students to understand, stated as something a student can do or say.
2. **Before they calculate.** One question that asks for a prediction or a choice of method.
3. **Wrong answer.** A plausible wrong answer, what it reveals, and a question that lets the student find the
   error.
4. **The model's slip.** Where an AI model typically loses credit on the exercise, from our dated records.
5. **Checked answer.** The answer, with a check value, verified independently.
6. **Follow-up.** A question the original answer does not settle, which shows whether understanding has changed.
7. **Optional.** An extra problem, an outside resource, a physical prop, or a visualization, where it helps a
   teacher make move 2, 3 or 6.
8. **Variant recipe.** What changes, what stays, and what makes an instance invalid, for unassisted checks with
   fresh numbers.
9. **Triage.** Core or optional, class time, and where the graded weight sits.

Each chapter also has a rubric for next-turn reports with a scored example, recipes for short oral defenses, and a
note on how AI models do on its exercises.

## A sample entry

This entry shows parts 1, 2, 3, 6 and 7.

**The model.** $`q = p_2 + 2p_1p_3^2`$. Students already have the formula and all three partial derivatives,
including $`\partial q/\partial p_3 = 4p_1p_3`$.

**What we want students to understand.** A derivative describes the response near one point. Equal steps in an
input need not give equal changes in the output.

**What to ask before they calculate.** "With the other inputs fixed, which has the larger effect on $`q`$:
increasing $`p_3`$ from 0.1 to 0.2, or from 0.8 to 0.9? Why?"

**What a plausible wrong answer reveals.** "The same, because both changes are 0.1." The student is reading the
size of the step, not the slope where it is taken. With $`p_1 = 1`$ the two rises are 0.06 and 0.34.

**An AI visualization.** With $`p_1 = 1`$, students ask an AI to plot $`q`$ against $`p_3`$ and mark the two rises.
The prediction they made first gives the plot a purpose. A correct plot shows a convex parabola,
$`q = p_2 + 2p_3^2`$, whose rises over $`[0.1, 0.2]`$ and $`[0.8, 0.9]`$ are 0.06 and 0.34. Check that before
using it.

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
| [Chapter 3 instructor guide](ch03_instructor_guide.md) | Nine-part entries for the six core exercises, the rubric with a scored example, and three oral-defense recipes |
| [Instance maker](checks/ch03_recipes.py) | Draws valid instances of every Chapter 3 recipe and rejects invalid ones; no AI model needed |
| [The solutions manual](../docs/solutions_manual_v1_28_0.pdf) | A worked solution to every exercise (draft v1_28_0) |
| [Chapter 3 student guide](../students/ch03_student_guide.md) | What students see for each exercise, and the next-turn report with its rubric |
| [Chapter 3 open solutions](../students/ch03_open_solutions.md) | All ten Chapter 3 solutions, every number checked |
| [The notebooks](../software/) | One Python notebook per chapter, for computing in class or as homework |

Guides for the other chapters will follow.
