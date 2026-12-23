[![Recursive Self-Improvement. Successive agents inherit and revise their improvement procedures. The exponential curve is an illustrative scenario.](assets/RSI-Circuit.gif)](paper/RSI-Foundations.pdf)

**Samuel Faria** · National Institute for Space Research (INPE)

**[Paper](paper/RSI-Foundations.pdf)** · [Figures](figures/README.md) · [Data](data/) · [Bibliography](references.bib) · [Reproducibility](REPRODUCIBILITY.md) · [BibTeX](paper/citation.bib)

## The Foundations of Self-Transforming Intelligence

An agent rewrites its code and solves a problem it once failed. Has it also become better at revising code?

One way to find out is to give the original and revised agents the same starting program, tools and computational budget. Each may propose changes, test them or keep the program intact. An independent evaluator then compares the programs they select on held-out tasks.

The choice to keep the original matters. [Li et al. (2026, Table 1B)](https://arxiv.org/abs/2612.16674v1) replayed edits to a mathematical grader on a common starting program. [Grading accuracy](data/replay.csv) averaged **42.2%** for the initial editor’s revisions and **50.3%** for the evolved editor’s revisions. The unmodified grader scored **51.8%**. The later editor outperformed its predecessor, yet its revisions still fell short of the original program on average.

[Graphical abstract](assets/RSI-Graphical-Abstract.pdf) · [Animated comparison](assets/RSI-Recursive-Trace.gif)

## Research questions

| Question | Analysis |
|:---|:---|
| What can an agent establish about a proposed rewrite before it runs? | [Computability](sections/03_computation.tex) · [AIXI](sections/04_universal.tex) · [Gödel Machines](sections/05_proof.tex) |
| Which part of an agent carries the ability to improve a successor? | [Inheritance](figures/lineage_anatomy.pdf) · [Component transfer](data/hyperagents_transfer.csv) |
| How much of a measured gain comes from selecting among many attempts? | [Experimental design](figures/evaluation_design.pdf) · [Comparative evidence](sections/16_comparative_evidence.tex) |
| Can a system revise its evaluator and still measure progress against the same objective? | [Semantic continuity](sections/17_semantic_continuity.tex) · [Oversight](sections/19_oversight.tex) |
| Under what conditions do future gains repay the cost of a revision? | [Resource bounds](sections/07_resources.tex) · [Acceleration](sections/21_acceleration.tex) |

## Citation

Samuel Faria. *[Recursive Self-Improvement: The Foundations of Self-Transforming Intelligence](paper/RSI-Foundations.pdf).* National Institute for Space Research (INPE), 17 December 2026.
