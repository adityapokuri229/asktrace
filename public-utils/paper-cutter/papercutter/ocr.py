"""OCR for scanned pages: Tesseract's word boxes grouped into lines, in PDF points."""
import csv
import io
import re
import shutil
import subprocess

import pymupdf


def lines(page, dpi):
    """The whole page, then narrow strips where question numbers sit: OCR often drops a number standing alone."""
    w, h = page.rect.width, page.rect.height
    found = _read(page.get_pixmap(dpi=dpi), dpi, "4")
    margin = pymupdf.Rect(0, 0, w * 0.14, h)
    extra = [l for l in _read(page.get_pixmap(dpi=dpi, clip=margin), dpi, "6")
             if not any(abs(l[1] - m[1]) < 6 and abs(l[0] - m[0]) < 10 for m in found)]
    # Answer tables put bare numbers in a boxed column further in: read it with digits only, two ways.
    x = w * 0.18
    pix = page.get_pixmap(dpi=300, clip=pymupdf.Rect(x, 0, w * 0.27, h))
    for mode in ("6", "11"):
        for l in _read(pix, 300, mode, digits=True):
            l = (l[0] + x, l[1], l[2] + x, l[3], l[4].strip(". "))
            if re.fullmatch(r"\d{1,2}", l[4]) and not any(
                    abs(l[1] - m[1]) < 6 and abs(l[0] - m[0]) < 12 and re.fullmatch(r"\d{1,2}\.?", m[4].strip()) for m in found + extra):
                extra.append(l)
    # "11." in the left margin of a question paper: a digits-only read catches ones dropped or misread above.
    x = w * 0.04
    for l in _read(page.get_pixmap(dpi=300, clip=pymupdf.Rect(x, 0, w * 0.16, h)), 300, "6", digits=True):
        m = re.fullmatch(r"(\d{1,2})\.\d?", l[4].strip())
        if m and not any(abs(l[1] - k[1]) < 6 and re.match(rf"\s*{m[1]}\s?[.,]", k[4]) for k in found + extra):
            extra.append((l[0] + x, l[1], l[2] + x, l[3], m[1] + "."))
    return sorted(found + extra, key=lambda l: (round(l[1]), l[0]))


def _read(pix, dpi, mode, digits=False):
    program = shutil.which("tesseract")
    if not program:
        raise RuntimeError("this page is a scan, and reading scans needs Tesseract (https://tesseract-ocr.github.io)")
    only = ["-c", "tessedit_char_whitelist=0123456789."] if digits else []
    tsv = subprocess.run([program, "stdin", "stdout", "-l", "eng", "--psm", mode, *only, "tsv"],
                         input=pix.tobytes("png"), capture_output=True, check=True).stdout.decode()
    rows = {}
    for r in csv.DictReader(io.StringIO(tsv), delimiter="\t", quoting=csv.QUOTE_NONE):
        if r["level"] == "5" and r["text"].strip():
            x, y, w, h = (int(r[k]) for k in ("left", "top", "width", "height"))
            rows.setdefault((r["block_num"], r["par_num"], r["line_num"]), []).append((x, y, x + w, y + h, r["text"]))
    k, out = 72 / dpi, []
    for words in rows.values():
        words.sort()
        out.append((min(w[0] for w in words) * k, min(w[1] for w in words) * k, max(w[2] for w in words) * k,
                    max(w[3] for w in words) * k, " ".join(w[4] for w in words)))
    return sorted(out, key=lambda l: (round(l[1]), l[0]))
