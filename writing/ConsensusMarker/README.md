# Consensus Marker writing project

This directory contains the writing and presentation artifacts for the German
consensus-marker project.

## Active files

- `LE2026-abstract.tex` and `LE2026-abstract.pdf`: final de-anonymised LE2026 abstract.
- `main.tex`, `model.tex`, and the experiment source files: working manuscript and model documents.
- `references.bib`: shared bibliography.
- `figures/`: reusable model figures.
- `archive/abstracts-before-LE2026/`: superseded abstract versions retained for provenance.
- `archive/preregistration-before-master/`: superseded anonymous preregistration.
- `archive/figures-before-LE2026/`: legacy figure exports retained for provenance.

## Building the abstract

From this directory, run:

```sh
latexmk -pdf LE2026-abstract.tex
```

Auxiliary files are ignored by Git. The final PDF is kept alongside its source
for submission and review.
