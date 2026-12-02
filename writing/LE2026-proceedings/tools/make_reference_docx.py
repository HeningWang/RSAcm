#!/usr/bin/env python3
"""Build a pandoc reference.docx from the IDSopen stylesheet.

Pandoc writes paragraphs with its own style names (Body Text, Block Text,
Bibliography, Image Caption, ...). The IDSopen stylesheet defines its formats
under other names (Normal, Quote, Literatureintrag, Bildbeischrift, ...).
This script copies the stylesheet and adds one alias style per pandoc name,
each based on the matching IDSopen style, so that every paragraph pandoc
writes inherits the IDSopen formatting, and blanks the sample running head.
The stylesheet itself is not changed.

Usage: make_reference_docx.py <Stylesheet_idsopen_en.docx> <reference.docx>
"""

import re
import sys
import zipfile
from pathlib import Path

# pandoc style id, pandoc style name, IDSopen style id it inherits from,
# extra run/paragraph properties (raw WordprocessingML, may be empty)
ALIASES = (
    ("BodyText", "Body Text", "Standard", ""),
    ("FirstParagraph", "First Paragraph", "Standard", ""),
    ("Compact", "Compact", "Standard", ""),
    ("Author", "Author", "Autor", ""),
    ("Date", "Date", "Autor", ""),
    ("Abstract", "Abstract", "Abstracts", ""),
    ("AbstractTitle", "Abstract Title", "Abstracts", "<w:rPr><w:b/></w:rPr>"),
    ("BlockText", "Block Text", "Zitat", ""),
    ("FootnoteText", "Footnote Text", "Funotentext", ""),
    ("Bibliography", "Bibliography", "Literatureintrag", ""),
    ("ImageCaption", "Image Caption", "Bildbeischrift", ""),
    ("TableCaption", "Table Caption", "Bildbeischrift", ""),
    ("Caption", "Caption", "Bildbeischrift", ""),
    ("CaptionedFigure", "Captioned Figure", "Standard",
     '<w:pPr><w:keepNext/><w:jc w:val="left"/></w:pPr>'),
    ("Figure", "Figure", "Standard",
     '<w:pPr><w:keepNext/><w:jc w:val="left"/></w:pPr>'),
    # Linguistic examples: "(1)<tab>text", continuation lines at 14 mm
    ("Example", "Example", "Standard",
     '<w:pPr><w:tabs><w:tab w:val="left" w:pos="794"/></w:tabs>'
     '<w:spacing w:before="112" w:after="112"/>'
     '<w:ind w:left="794" w:hanging="794"/><w:jc w:val="left"/></w:pPr>'),
    # Cells of the word-aligned gloss table
    ("GlossCell", "Gloss Cell", "Standard",
     '<w:pPr><w:spacing w:before="0" w:after="0"/><w:jc w:val="left"/></w:pPr>'),
    # Labelled display equation: formula, then "(n)" at the right margin
    ("Equation", "Equation", "Standard",
     '<w:pPr><w:tabs><w:tab w:val="center" w:pos="4026"/>'
     '<w:tab w:val="right" w:pos="8051"/></w:tabs><w:jc w:val="left"/></w:pPr>'),
)

STYLE_ID_RE = re.compile(r'w:styleId="([^"]+)"')
RUN_RE = re.compile(r"<w:r(?:\s[^>]*)?>.*?</w:r>", re.S)
HEADER_RE = re.compile(r"word/header\d*\.xml")


def blank_header(header_xml: str) -> str:
    """Remove the sample running head ("Stylesheet for IDSopen"); the
    publisher sets running heads (guidelines 4.7). Footers keep the page number."""
    return RUN_RE.sub("", header_xml)


def alias_xml(style_id: str, name: str, based_on: str, extra: str) -> str:
    return (
        f'<w:style w:type="paragraph" w:customStyle="1" w:styleId="{style_id}">'
        f'<w:name w:val="{name}"/><w:basedOn w:val="{based_on}"/>'
        f"<w:qFormat/>{extra}</w:style>"
    )


def add_aliases(styles_xml: str) -> str:
    existing = set(STYLE_ID_RE.findall(styles_xml))
    missing_bases = {b for _, _, b, _ in ALIASES} - existing
    if missing_bases:
        raise SystemExit(f"Stylesheet lacks expected styles: {sorted(missing_bases)}")
    new = "".join(
        alias_xml(sid, name, base, extra)
        for sid, name, base, extra in ALIASES
        if sid not in existing
    )
    if "</w:styles>" not in styles_xml:
        raise SystemExit("styles.xml has no closing </w:styles> tag")
    return styles_xml.replace("</w:styles>", new + "</w:styles>")


def build(src: Path, dst: Path) -> None:
    if not src.is_file():
        raise SystemExit(f"Stylesheet not found: {src}")
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/styles.xml":
                data = add_aliases(data.decode("utf-8")).encode("utf-8")
            elif HEADER_RE.fullmatch(item.filename):
                data = blank_header(data.decode("utf-8")).encode("utf-8")
            zout.writestr(item, data)
    print(f"wrote {dst}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    build(Path(sys.argv[1]), Path(sys.argv[2]))
