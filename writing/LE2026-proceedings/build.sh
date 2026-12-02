#!/usr/bin/env bash
# Build the IDSopen submission from a LaTeX manuscript.
#
#   ./build.sh [paper/main.tex] [references.bib]   (default bib: ../pre-registration/references.bib)
#
# Produces in build/<name>/:
#   <name>.docx            the submission file (Word, IDSopen styles)
#   <name>.pdf             reference PDF compiled with LaTeX
#   figures/Figure_N.tif   300 dpi figure files for separate submission
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
TOOLS="$HERE/tools"
SRC="${1:-$HERE/paper/main.tex}"
BIB="${2:-$HERE/../pre-registration/references.bib}"

for cmd in pandoc magick pdftoppm latexmk python3; do
  command -v "$cmd" >/dev/null || { echo "missing tool: $cmd" >&2; exit 1; }
done
[[ -f "$SRC" ]] || { echo "manuscript not found: $SRC" >&2; exit 1; }
[[ -f "$BIB" ]] || { echo "bibliography not found: $BIB" >&2; exit 1; }

SRC="$(cd "$(dirname "$SRC")" && pwd)/$(basename "$SRC")"
BIB="$(cd "$(dirname "$BIB")" && pwd)/$(basename "$BIB")"
SRCDIR="$(dirname "$SRC")"
NAME="$(basename "$SRC" .tex)"
OUT="$HERE/build/$NAME"
mkdir -p "$OUT/figures"
rm -f "$OUT"/figures/*.tif

# 1. Reference template: IDSopen stylesheet + pandoc style aliases
if [[ ! -f "$TOOLS/reference.docx" || "$HERE/Stylesheet_idsopen_en.docx" -nt "$TOOLS/reference.docx" \
      || "$TOOLS/make_reference_docx.py" -nt "$TOOLS/reference.docx" ]]; then
  python3 "$TOOLS/make_reference_docx.py" "$HERE/Stylesheet_idsopen_en.docx" "$TOOLS/reference.docx"
fi

# 2. Word file. The filter must run before citeproc.
echo "== Word"
(cd "$SRCDIR" && pandoc "$SRC" \
  -f latex+raw_tex \
  --resource-path="$SRCDIR" \
  --lua-filter="$TOOLS/idsopen.lua" \
  -M idsopen-figdir="$OUT/figures" \
  --citeproc --bibliography="$BIB" --csl="$TOOLS/idsopen.csl" \
  -M reference-section-title="References" \
  -M link-citations=false \
  --reference-doc="$TOOLS/reference.docx" \
  -o "$OUT/$NAME.docx")

# 3. Reference PDF
echo "== PDF"
(cd "$SRCDIR" && TEXINPUTS="$TOOLS:${TEXINPUTS:-}" BIBINPUTS="$(dirname "$BIB"):${BIBINPUTS:-}" \
  latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir="$OUT/latex" "$SRC" >/dev/null) \
  && cp "$OUT/latex/$NAME.pdf" "$OUT/$NAME.pdf" \
  || echo "LaTeX failed; see $OUT/latex/$NAME.log" >&2

# 4. Figure resolution check (14.2 cm type area at 300 dpi = 1677 px)
echo "== Figures"
shopt -s nullglob
for f in "$OUT"/figures/*.tif; do
  w=$(magick identify -format '%w' "$f[0]")
  flag=""; (( w < 1677 )) && flag="  <- below 300 dpi at full type-area width"
  echo "  $(basename "$f"): ${w}px wide$flag"
done

echo "Done: $OUT"
