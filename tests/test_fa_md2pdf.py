import tempfile
import unittest
from pathlib import Path

from fa_md2pdf import convert


class ConvertTest(unittest.TestCase):
    def test_persian_pdf_created(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out.pdf"
            convert("# سلام\n\nمتن فارسی با نیم‌فاصله و عدد 123.\n", out)
            self.assertTrue(out.exists())
            self.assertTrue(out.read_bytes().startswith(b"%PDF"))
            self.assertGreater(out.stat().st_size, 5000)


if __name__ == "__main__":
    unittest.main()
