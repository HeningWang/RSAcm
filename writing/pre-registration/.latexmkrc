# Route auxiliary files to build/ while keeping compiled PDFs beside sources.
$aux_dir = 'build';
$out_dir = '.';
$pdf_mode = 1;
$pdflatex = 'pdflatex -interaction=nonstopmode -synctex=1 %O %S';
$bibtex_use = 2;
