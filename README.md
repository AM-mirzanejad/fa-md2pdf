<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f766e,100:134e4a&height=190&section=header&text=fa-md2pdf&fontSize=64&fontColor=ffffff&fontAlignY=38&desc=Markdown%20to%20PDF%20that%20finally%20gets%20Persian%20right&descAlignY=58&descSize=17" width="100%" alt="fa-md2pdf"/>

[![Live demo](https://img.shields.io/badge/▶_Live_demo-try_it_now-0f766e?style=for-the-badge)](https://am-mirzanejad.github.io/fa-md2pdf/)
[![GitHub stars](https://img.shields.io/github/stars/AM-mirzanejad/fa-md2pdf?style=for-the-badge&color=f59e0b)](https://github.com/AM-mirzanejad/fa-md2pdf/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-111827?style=for-the-badge)](LICENSE)
[![Persian](https://img.shields.io/badge/فارسی-README-0f766e?style=for-the-badge)](README.fa.md)

**RTL layout · Vazirmatn font · correct letter shaping · ZWNJ · math · code · tables**
**Free, in your browser — nothing is sent to a server.**

</div>

---

## ✨ Why fa-md2pdf?

Every Persian writer knows the pain: paste Persian Markdown into a generic
converter and get broken letters, reversed lines, and numbers in the wrong
place. fa-md2pdf is built Persian-first, so the output is simply correct.

| | Generic converters | **fa-md2pdf** |
|---|---|---|
| Persian letter shaping | ❌ broken | ✅ correct |
| Right-to-left layout | ⚠️ partial | ✅ native |
| ZWNJ (نیم‌فاصله) | ❌ lost | ✅ preserved |
| Mixed English + numbers | ❌ scrambled | ✅ bidi-correct |
| Persian font | ❌ none | ✅ Vazirmatn |
| Install / signup | often required | ✅ none, in-browser |
| Privacy | uploads your text | ✅ 100% client-side |

## 🚀 Use it now

**[am-mirzanejad.github.io/fa-md2pdf](https://am-mirzanejad.github.io/fa-md2pdf/)** — no install, no signup.

1. Write or drop your `.md` file
2. Pick a color, cover page, and table of contents
3. Download a clean, searchable PDF

## 🎛 Features

- 📝 **Live editor + A4 preview** with zoom
- 🌐 **Persian / English interface**, one click
- ↔️ **Auto direction** detection, RTL or LTR
- 🎨 **12 accent colors**, font size and line-height controls
- 📄 **Cover page + automatic table of contents**
- ∑ **Math** with KaTeX · `</>` **syntax-highlighted code**
- 📊 Tables, task lists, blockquotes, images
- 📂 Open / save `.md`, drag & drop, autosave in browser
- 🌙 Dark mode · ⌨️ `Ctrl+S` to download
- 🔒 **Private by design** — everything runs locally

## 💻 CLI & Python API

Prefer the terminal? Same engine, fully offline:

```bash
pip install fa-md2pdf
fa-md2pdf notes.md --toc
```

```python
from fa_md2pdf import convert_file

convert_file("notes.md", toc=True)
```

Frontmatter `title` and `author` become a cover page. Themes:
`--theme academic` (default) and `--theme technical`.

## 🛠 How it works

```mermaid
flowchart LR
    A[Markdown] --> B[marked + DOMPurify]
    B --> C[KaTeX math]
    B --> D[highlight.js code]
    C --> E[A4 preview]
    D --> E
    E --> F[Print-ready PDF]
```

The web app is a single static page (GitHub Pages). The CLI uses
Pandoc + Typst with the bundled Vazirmatn font (SIL OFL 1.1).

## 🤝 Contributing

Issues and pull requests are welcome — especially new themes, RTL presets
for Arabic/Urdu/Hebrew, and font options. If fa-md2pdf saved your جزوه,
a ⭐ star helps other Persian writers find it.

## 📄 License

MIT. Bundled Vazirmatn font under SIL OFL 1.1.

<div align="center">

Made with ❤️ for Persian writers · [Live demo](https://am-mirzanejad.github.io/fa-md2pdf/) · [فارسی](README.fa.md)

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:134e4a,100:0f766e&height=90&section=footer" width="100%" alt=""/>

</div>
