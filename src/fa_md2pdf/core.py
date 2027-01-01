"""Persian/RTL Markdown -> PDF via Pandoc + Typst, fully offline."""
from __future__ import annotations

import re
import tempfile
from pathlib import Path

import pypandoc
import typst

FONTS = Path(__file__).parent / "fonts"
PERSIAN_RE = re.compile(r"[\u0600-\u06FF\uFB50-\uFDFF\uFE70-\uFEFF]")


def _preamble(title: str, author: str, toc: bool, theme: str) -> str:
    accent = "#1a5276" if theme == "academic" else "#14532d"
    cover = ""
    if title:
        cover = (
            f'#align(center)[#v(6em) #text(size: 26pt, weight: "bold", '
            f'fill: rgb("{accent}"))[{title}]'
        )
        if author:
            cover += f" \\ #v(1em) #text(size: 14pt)[{author}]"
        cover += "]\n#pagebreak()\n"
    toc_block = '#outline(title: "فهرست مطالب")\n#pagebreak()\n' if toc else ""
    return f"""
#set page(paper: "a4", margin: (x: 2.2cm, y: 2.4cm),
  numbering: "1", number-align: center)
#set text(font: "Vazirmatn", size: 11.5pt, lang: "fa", dir: rtl)
#set par(justify: true, leading: 0.85em, spacing: 1.1em)
#show heading: it => block(above: 1.4em, below: 0.7em)[
  #text(fill: rgb("{accent}"), weight: "bold")[#it.body]]
#show raw.where(block: true): it => block(
  fill: rgb("#f4f6f7"), inset: 10pt, radius: 6pt, width: 100%)[
  #set text(dir: ltr, size: 9.5pt)
  #it]
#show table: it => block(inset: 4pt)[#it]
{cover}{toc_block}
"""


def _frontmatter(markdown: str) -> tuple[dict, str]:
    meta: dict[str, str] = {}
    if markdown.startswith("---"):
        end = markdown.find("\n---", 3)
        if end != -1:
            for line in markdown[3:end].splitlines():
                if ":" in line:
                    key, value = line.split(":", 1)
                    meta[key.strip()] = value.strip().strip("\"'")
            markdown = markdown[end + 4:]
    return meta, markdown


def convert(markdown: str, output: str | Path, *, title: str = "",
            author: str = "", toc: bool = False,
            theme: str = "academic") -> Path:
    meta, body_md = _frontmatter(markdown)
    title = title or meta.get("title", "")
    author = author or meta.get("author", "")
    body = pypandoc.convert_text(
        body_md, "typst", format="gfm",
        extra_args=["--standalone=false"])
    document = _preamble(title, author, toc, theme) + body
    output = Path(output)
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "doc.typ"
        source.write_text(document, encoding="utf-8")
        typst.compile(str(source), output=str(output),
                      font_paths=[str(FONTS)])
    return output


def convert_file(source: str | Path, output: str | Path | None = None,
                 **kwargs) -> Path:
    source = Path(source)
    if output is None:
        output = source.with_suffix(".pdf")
    return convert(source.read_text(encoding="utf-8"), output, **kwargs)
