# Reproducibility

## Manuscript

Run from the directory containing [main.tex](main.tex):

```sh
make check
make pdf
```

`make check` uses Python 3.10 or later and the standard library. It checks citation keys, URL consistency, medians, metric directions and selected calculations. [Source notes](REVISIONS.md) describe the scope of the evidence review.

`make pdf` produces `main.pdf` with latexmk, XeLaTeX and BibTeX. A full TeX Live installation includes the required packages. The build uses the figures in [figures/](figures/) and the section order in [main.tex](main.tex). The [reference PDF](paper/RSI_Golden_Samuel_F_Faria.pdf) is independent of the build.

[references-print.bib](references-print.bib) abbreviates bylines with more than ten authors. To use longer bylines, change the bibliography basename in `main.tex` to `references`. This can affect pagination.

## Figures

```sh
python3 -m pip install -r requirements.txt
make diagrams
make plots
```

These commands replace the corresponding exports in [figures/](figures/). XeLaTeX and PyMuPDF render the TikZ diagrams. NumPy and Matplotlib regenerate the plots from reported observations and analytical models. The [gallery](figures/README.md) links each figure to its source.

[Graphical abstract](assets/RSI-Graphical-Abstract.pdf) · [SVG](assets/RSI-Graphical-Abstract.svg) · [PNG](assets/RSI-Graphical-Abstract.png) · [Animation](assets/RSI-Recursive-Trace.gif)

## Evidence and calculations

| Analysis | Inputs |
|:---|:---|
| Citation provenance | [Evidence ledger](data/evidence_ledger.csv) · [Bibliographic metadata](data/bibliographic_metadata.json) |
| Analytical models | [Parameters](data/analytical_data.json) · [Regime boundary](data/regime_boundary.csv) |
| GEPA and HyperAgents | [Reported results](data/empirical_data.json) · [Component transfer](data/hyperagents_transfer.csv) |
| Scientific research and grading | [RSI4S contrasts](data/rsi4s_deltas.csv) · [Edit replay](data/replay.csv) |
| Interpretation | [SAHOO](data/source_notes.md) · [Study design and limitations](REVISIONS.md) |

The [workbook](data/figure_data.xlsx) contains the original analytical series and selected empirical data. Regenerating it with [make_workbook.mjs](make_workbook.mjs) requires Node.js and `@oai/artifact-tool`.

The cited paper version determines the value used in each transcription. Recalculating reported contrasts does not reproduce the original training runs or agent evaluations.
