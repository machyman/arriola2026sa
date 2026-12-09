**Website:** [machyman.github.io/arriola2026sa](https://machyman.github.io/arriola2026sa)

# arriola2026sa: *Foundations of Sensitivity Analysis*

Companion repository for the book *Foundations of Sensitivity Analysis: From Local to Global Sensitivity* by
Leon M. Arriola and James M. Hyman. The book is in preparation for submission to the SIAM *Computational Science
and Engineering* series. It has not been submitted, is not under review, and has not been accepted for publication.

> 📘 **Read the draft:** [the book](docs/sensitivity_analysis_book_v1_28_0.pdf) and
> [the solutions manual](docs/solutions_manual_v1_28_0.pdf), version v1_28_0. Both are preliminary versions, not
> yet edited by SIAM, free to read and download.

**Drafts:** v1_28_0 &nbsp;·&nbsp; **Notebooks and library:** v1_33_0 &nbsp;·&nbsp; **License:** MIT (see
[License](#license))

---

## Find your path

Everything here is public by design, solutions included. Start with whichever description fits you.

- **Learning sensitivity analysis, on your own or in a course?** Start with [For students](students/). Work each
  exercise yourself, check your work, and only then compare it with the open solution. Chapter 3 has a student
  guide and open solutions, with every number checked; the solutions manual covers every chapter.
- **Want to run the examples?** Each chapter has a Python notebook that opens in Google Colab with one click, with
  nothing to install. See [Software](software/).
- **Teaching from the book?** [For instructors](instructors/) has the Chapter 3 instructor guide, public like
  everything else here. Each term's test instances are made from its recipes and kept privately by the
  instructor.
- **Working in MATLAB?** The reference library is in [software/matlab/core](software/matlab/core/) and its sibling
  folders, with an automated test suite.
- **Found an error?** [Errata](ERRATA.md) says how to report it.

---

## About this book

*Foundations of Sensitivity Analysis* is a graduate textbook that develops sensitivity analysis as a mathematical
discipline. It is organized around four unifying ideas: the sensitivity index as a normalized derivative; the
adjoint as the transpose in whatever space you are working in; local sensitivity analysis as a linearization; and,
underlying all of them, that a sensitivity index describes a model rather than the world. The SIR epidemic model is
the running example across all nine chapters. The book assumes calculus, linear algebra and ordinary differential
equations.

---

## What's in this repository

### The book

| Material | What it is |
|---|---|
| [The book](docs/) | The draft of the book and of the solutions manual, v1_28_0 |

### For students

| Material | What it is |
|---|---|
| [For students](students/) | How to use the open solutions so they teach rather than tell |
| [Chapter 3 student guide](students/ch03_student_guide.md) | One entry per exercise, a tutor setup, and a worked next-turn report |
| [Chapter 3 open solutions](students/ch03_open_solutions.md) | The chapter summary and all ten solutions, every number checked |

### For instructors

| Material | What it is |
|---|---|
| [For instructors](instructors/) | The nine-part entry, a sample, and what is available now |
| [Chapter 3 instructor guide](instructors/ch03_instructor_guide.md) | Entries for the six core exercises, the rubric with a scored example, and oral-defense recipes |

### Software

| Material | What it is |
|---|---|
| [Software](software/) | Nine Python notebooks, one per chapter, each with a Colab badge |
| [MATLAB library](software/matlab/core/) | Core, forward sensitivity, adjoint and global SA routines, with tests |

### About this repository

| Material | What it is |
|---|---|
| [Errata](ERRATA.md) | How to report an error, and confirmed corrections |
| [CHANGELOG.md](CHANGELOG.md) | Changes to the companion materials, by manuscript version |
| [CITATION.cff](https://github.com/machyman/arriola2026sa/blob/main/CITATION.cff) | Citation metadata |
| [LICENSE](https://github.com/machyman/arriola2026sa/blob/main/LICENSE) | The MIT License |

---

## Citation

GitHub renders a **Cite this repository** button from `CITATION.cff`, in the sidebar on the repository home page.
It offers APA and BibTeX and stays in step with the version recorded there.

To cite a specific draft, give its version. It appears in the filename, on the title page and in the footer of
every page:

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

---

## Use of AI tools

Generative AI tools were used in preparing the book and these materials, including in writing and
testing the companion code and in checking numerical results against independent computation. The
book's Preface carries the full declaration and the verification that assistance was subject to.

---

## License

The code, the solutions and the guides in this repository are released under the MIT License (see
[`LICENSE`](https://github.com/machyman/arriola2026sa/blob/main/LICENSE)). The book's text is released under the same license from manuscript version v1_33_0 on,
as that version's copyright page states; the v1_28_0 drafts posted here predate the change. The book is in
preparation for submission to SIAM and no publishing agreement is in place.

---

*Leon Arriola died before this book was finished. The work is his as much as anyone's.*
