#!/bin/sh
# Print poster.html to poster.pdf (A0) with headless Chrome. Run from this folder.
set -e
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --allow-file-access-from-files \
  --print-to-pdf="$(pwd)/poster.pdf" "file://$(pwd)/poster.html" 2>/dev/null
pdfinfo poster.pdf | grep -E 'Pages|Page size'
