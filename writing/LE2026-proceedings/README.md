# LE2026 proceedings (IDSopen)

IDSopen accepts only Word files (docx/doc/rtf) plus a PDF for reference, and
asks for figures as separate files. The paper is written in LaTeX here and
converted with pandoc.

## Build

```sh
./build.sh                              # paper/main.tex, ../pre-registration/references.bib
./build.sh paper/main.tex other.bib     # explicit paths
```

Output in `build/main/`:

| File | Purpose |
|---|---|
| `main.docx` | submission file in the IDSopen styles |
| `main.pdf` | reference PDF (LaTeX, `tools/idsopen.sty`) |
| `figures/Figure_N.tif` | 300 dpi figures for separate submission |

The build prints every LaTeX command that did not reach the Word file and
warns about figures narrower than 1677 px (14.2 cm at 300 dpi).

Requires `pandoc` (3.1+), `magick`, `pdftoppm`, `latexmk`, `python3`.

## Tools

| File | Role |
|---|---|
| `Stylesheet_idsopen_en.docx` | publisher's stylesheet, left unchanged |
| `tools/make_reference_docx.py` | adds pandoc style names as aliases of the IDSopen styles, blanks the sample running head → `tools/reference.docx` |
| `tools/idsopen.lua` | heading numbers as text, figure/table/example/equation numbering, `\ref` resolution, gloss tables, TIFF export |
| `tools/idsopen.csl` | IDSopen citation and bibliography format (guidelines 6.1–6.2) |
| `tools/idsopen.sty` | LaTeX approximation of the layout for the PDF |

## Writing rules (so that LaTeX and Word agree)

- Use `\section`, `\subsection`, … normally; numbers are written into the Word
  headings as text. `\section*` stays unnumbered.
- Cite with `\citet` / `\citep`, page numbers as `\citep[12--14]{key}`.
  Output: Müller (2001), (Müller 2001: 12–14), Schneider/Meier (1997), Müller et al. (1998).
- Mark non-English bibliography titles with `langid = {german}`; English
  titles are set in title case, other titles keep their bib spelling.
- Examples use gb4e:
  ```latex
  \begin{exe}
  \ex\label{ex:a}
  \gll Impfungen sind ja sicher\\
       vaccination.\textsc{pl} be.\textsc{3pl} \textsc{ptcl} safe\\
  \glt `Vaccinations are, as you know, safe.'
  \end{exe}
  ```
  Unglossed examples: `\ex text \trans 'translation'`. A judgment goes in
  brackets: `\ex[*]{...}`. `xlist` sub-examples are flattened, so avoid them.
- Equations: only labelled display equations get a number, `\eqref{eq:x}`.
- Figures: one image per figure. Compose panels into a single file in the
  plotting script instead of using `subfigure`. Subfigures still convert, but
  they become separate TIFFs (`Figure_2a.tif`, …).
- Tables: `tabular` with `booktabs`, no wider than the 14.2 cm type area.
- Do not define your own macros for content; pandoc drops what it cannot read.
- Put contact information for all authors at the end (guidelines section 8).

## Checks before submission

- Open `main.docx` in Word once: equations and gloss alignment only show
  correctly there (Quick Look renders neither).
- Send the docx, the PDF and `figures/*.tif` to the proceedings editors.
