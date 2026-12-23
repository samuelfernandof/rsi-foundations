# Recursive Self-Improvement: The Foundations of Self-Transforming Intelligence

Samuel F Faria · National Institute for Space Research (INPE) · 17 December 2026

This is the updated source distribution for the English survey. It retains the original title, section order, typography, page geometry and monochrome contents. The English text, linked PDF and data use the same 245 citation keys. REVISIONS.md documents the changes and the scope of verification.

## Build

From this directory, with a recent TeX Live installation, run:

    latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex

Equivalent commands: xelatex main.tex, bibtex main, xelatex main.tex, xelatex main.tex. Use XeLaTeX for the reference pagination. The preamble also supports pdfLaTeX. Installed packages must include Latin Modern, fontspec, microtype, xurl, natbib, titlesec, mathtools and TikZ. All plots are included. No network, web service, research PDF or special font installation is required with a full TeX Live distribution.

The paper uses references-print.bib. Entries with more than ten authors are shortened to six followed by et al. references.bib retains the longer bylines. For the full author lists in print, change the bibliography basename in main.tex to references; pagination will change. The preprint version cited is controlling for a transcribed value. An unversioned arXiv URL resolves to a record that may change.

## Files and consistency checks

- sections/ contains the 24 sections and four appendices. The source names for the last three sections reflect their historical insertion order; main.tex controls the numbering.
- figures/ contains thirteen TikZ diagrams, six numerical plots, and a vector PDF and PNG for every figure.
- data/evidence_ledger.csv links each cited work to the depth of review during this update, the prior consultation category, and a locator where applicable. data/bibliographic_metadata.json is a companion catalog. Older descriptive fields, including abstracts and historical status, are retained where available; check_december and the ledger describe this review.
- data/analytical_data.json and data/regime_boundary.csv contain analytical illustrations. data/empirical_data.json contains the GEPA and 200-iteration HyperAgents source values. data/figure_data.xlsx provides these and the original analytical series. The new plot uses data/hyperagents_transfer.csv. The transfer signs and patch effects are in data/rsi4s_deltas.csv and data/replay.csv.
- Run python check_values.py with Python 3.10 or newer to check citation and URL consistency, medians, metric directions, changes in percentage points and selected arithmetic. It uses the standard library only.
- To redraw the six numeric plots run python make_figures.py, python make_empirical_figures.py and python make_components.py with NumPy and Matplotlib installed. make_workbook.mjs is optional and uses Node.js and @oai/artifact-tool. The supplied workbook can be read directly.
- data/source_notes.md documents the SAHOO qualification. REVISIONS.md explains the design and interpretation of the other checks.

The distribution reconstructs the figures from reported observations and analytical models. It does not contain the agents, model weights or underlying research datasets.

## Standalone artwork

Install the optional Python dependencies with `python3 -m pip install -r requirements.txt`. Run `make diagrams` to render the thirteen TikZ diagrams with XeLaTeX and PyMuPDF. Run `make plots` to redraw the six quantitative plots with NumPy and Matplotlib. These commands replace the corresponding exports in figures/. Run `make pdf` to rebuild the manuscript; the compiled document is main.pdf. The original December PDF in paper/ is a fixed reference.

The following checks are independent of the drawing tools: `make check` requires only Python 3.10+ and the standard library. The source build and the archived PDF may differ in timestamps or PDF identifiers.
