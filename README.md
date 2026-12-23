[![Recursive Self-Improvement: The Foundations of Self-Transforming Intelligence. Four illustrative generations pass revised search procedures and records of rejected proposals to their successors.](assets/RSI-Recursive-Trace.gif)](paper/RSI_Golden_Samuel_F_Faria.pdf)

**[Read the survey · 98 pages](paper/RSI_Golden_Samuel_F_Faria.pdf)** · [19 figures](figures/README.md) · [References](references.bib) · [Evidence ledger](data/evidence_ledger.csv) · [Reproduction](REPRODUCIBILITY.md)

Graphical abstract: [SVG](assets/RSI-Graphical-Abstract.svg) · [PNG](assets/RSI-Graphical-Abstract.png) · [PDF](assets/RSI-Graphical-Abstract.pdf) · [Animation](assets/RSI-Recursive-Trace.gif)

## Recursive Self-Improvement: The Foundations of Self-Transforming Intelligence

**Samuel F Faria** · National Institute for Space Research (INPE) · 17 December 2026

Suppose a coding agent rewrites itself and doubles the number of problems it can solve. Give the original and revised agents the same faulty program, the same tools, and a day to work. Which one will deliver the better repair?

This survey asks what a successor inherits from its predecessor and how to measure the value of that inheritance. It connects computability, AIXI, Gödel Machines and reflective reasoning to experiments in which agents edit their own software, retain research results, and change how they judge future proposals.

In the animation, the upper arcs trace the reuse of an earlier search procedure. The lower paths show how a rejected edit can still leave useful information in memory. This sequence illustrates the mechanism. The [comparison in the paper](figures/succession.pdf) asks whether that mechanism yields better revisions under a common budget.

## Reading guide

| Question | Sections | Starting point |
|---|---:|---|
| What counts as recursive improvement? | 1–2 | [Systems, successors, and comparison](sections/02_formalization.tex) |
| Which changes can a system predict, verify or afford? | 3–8 | [Proof-directed self-modification](sections/05_proof.tex) |
| What can a successor inherit in practice? | 9–15 | [Self-modifying coding agents](sections/13_coding_agents.tex) |
| How do we separate a better solver from a better editor? | 16 | [Comparative evidence](sections/16_comparative_evidence.tex) |
| Which objectives and judgments survive a change? | 17–20 | [Scalable oversight](sections/19_oversight.tex) |
| What would sustain acceleration across generations? | 21–24 | [Resource constraints](sections/21_acceleration.tex) · [Research agenda](sections/22_research_agenda.tex) |

## Data and figures

All **19 figures** are available as individual vector PDFs and PNGs. The [gallery](figures/README.md) links each one to its editable source. The [bibliography](references.bib) contains 245 works. The [December revision record](REVISIONS.md) explains how sources were checked and which estimates were transcribed.

| Analysis | Data | Interpretation |
|---|---|---|
| Component transfer | [20 observations](data/hyperagents_transfer.csv) | Test gains after 50 iterations, separate from 200-iteration endpoints |
| Scientific research | [RSI4S contrasts](data/rsi4s_deltas.csv) | Directions of change in six settings with different units |
| Patch replay | [Gain and loss](data/replay.csv) | Performance relative to the same unedited parent |
| Analytical models | [Inputs and calculations](data/analytical_data.json) · [Boundary](data/regime_boundary.csv) | Consequences of stated assumptions, not forecasts |

## Build

```sh
make check      # citation coverage and arithmetic; Python 3.10+
make pdf        # build main.pdf with XeLaTeX, BibTeX and latexmk
```

The archived [manuscript](paper/RSI_Golden_Samuel_F_Faria.pdf) stays intact when you rebuild. See [REPRODUCIBILITY.md](REPRODUCIBILITY.md) for dependencies and figure generation. Recreating a chart from reported results does not rerun the original experiments.

## Citation

Faria, Samuel F. (2026). *Recursive Self-Improvement: The Foundations of Self-Transforming Intelligence*. Research manuscript, 17 December 2026. [BibTeX](paper/citation.bib) · [Citation metadata](CITATION.cff)
