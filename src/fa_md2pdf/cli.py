import argparse
import sys
from pathlib import Path

from . import __version__
from .core import convert_file


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="fa-md2pdf",
        description="Markdown to PDF that finally gets Persian right.")
    parser.add_argument("--version", action="version",
                        version=f"fa-md2pdf {__version__}")
    parser.add_argument("input", help="Markdown file")
    parser.add_argument("-o", "--output", help="output PDF path")
    parser.add_argument("--title", default="")
    parser.add_argument("--author", default="")
    parser.add_argument("--toc", action="store_true",
                        help="add table of contents")
    parser.add_argument("--theme", choices=("academic", "technical"),
                        default="academic")
    args = parser.parse_args(argv)
    source = Path(args.input)
    if not source.exists():
        print(f"fa-md2pdf: no such file: {source}", file=sys.stderr)
        return 2
    output = convert_file(source, args.output, title=args.title,
                          author=args.author, toc=args.toc,
                          theme=args.theme)
    print(f"created {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
