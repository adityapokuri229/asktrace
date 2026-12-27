"""Pages as lines with boxes, from the text layer or, for scans, from Tesseract."""
import re
from dataclasses import dataclass

import pymupdf
from PIL import Image

from . import ocr

DPI = 200
SCALE = DPI / 72  # pixels in one PDF point


@dataclass
class Line:
    x0: float
    y0: float
    x1: float
    y1: float
    text: str
    ocr: bool = False


@dataclass
class Page:
    index: int
    width: float
    height: float
    lines: list
    scanned: bool


def text_lines(page):
    out = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            # Some papers store spaces as control characters: read them as spaces.
            text = re.sub(r"[\x00-\x08\x0b-\x1f]+", " ", "".join(s["text"] for s in line["spans"])).strip()
            if text:
                x0, _, x1, _ = line["bbox"]
                # Some PDFs report boxes twice the text height: use the baseline and font size instead.
                y0 = min(s["origin"][1] - s["size"] * 0.8 for s in line["spans"])
                y1 = max(s["origin"][1] + s["size"] * 0.25 for s in line["spans"])
                out.append(Line(x0, y0, x1, y1, text))
    return sorted(out, key=lambda l: (round(l.y0), l.x0))


def load(path):
    doc = pymupdf.open(path)
    pages = []
    for i, page in enumerate(doc):
        lines = text_lines(page)
        # Few letters but something drawn: a scan. (A blank page is just blank.)
        scanned = sum(len(l.text) for l in lines) < 200 and bool(page.get_images() or not lines and page.get_drawings())
        if scanned:
            # Keep a thin text layer too: some files lay typed question numbers over a scan.
            read = [Line(*box, ocr=True) for box in ocr.lines(page, DPI)]
            read = [o for o in read if not any(abs(o.y0 - t.y0) < 10 and abs(o.x0 - t.x0) < 12
                                               and o.text[:3].strip() == t.text[:3].strip() for t in lines)]
            lines = sorted(lines + read, key=lambda l: (round(l.y0), l.x0))
        pages.append(Page(i, page.rect.width, page.rect.height, lines, scanned))
    return doc, pages


def render(doc, index, clip):
    """A region of a page as a grey PIL image."""
    pix = doc[index].get_pixmap(dpi=DPI, clip=pymupdf.Rect(clip), colorspace=pymupdf.csGRAY)
    return Image.frombytes("L", (pix.width, pix.height), pix.samples)
