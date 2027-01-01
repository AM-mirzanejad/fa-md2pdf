# fa-md2pdf

**Markdown to PDF that finally gets Persian right.**

RTL layout, Vazirmatn font, correct letter shaping, ZWNJ, mixed English
and numbers, tables and code — in one command, fully offline.

**Use it now, free, in your browser: https://am-mirzanejad.github.io/fa-md2pdf/**

```bash
pip install fa-md2pdf
fa-md2pdf notes.md --toc
```

Python API:

```python
from fa_md2pdf import convert_file
convert_file("notes.md", toc=True)
```

Frontmatter `title` and `author` become a cover page. Themes:
`--theme academic` (default) and `--theme technical`.

Persian documentation: [README.fa.md](README.fa.md)

MIT. Bundled Vazirmatn font under SIL OFL 1.1.
