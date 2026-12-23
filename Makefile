PYTHON ?= python3
.PHONY: check pdf diagrams plots

check:
	$(PYTHON) check_values.py

pdf:
	latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex

diagrams:
	$(PYTHON) scripts/render_diagrams.py

plots:
	$(PYTHON) make_figures.py
	$(PYTHON) make_empirical_figures.py
	$(PYTHON) make_components.py
