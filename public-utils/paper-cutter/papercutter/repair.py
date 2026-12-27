"""Fix the edges of a crop by looking at the page's ink. The text alone gets three things wrong:

1. A matrix, fraction or integral on a question's first line rises above it, so its top is cut off.
2. A fraction hanging below the last line is cut off at the bottom.
3. A figure under the last line has no text, so it is left out.
"""
import numpy as np
import pymupdf

from .layout import footer
from .pdfs import SCALE, render
from .render import PAD, erase_qr

AIR = 4      # points of white kept around what is found
REACH = 60   # points searched above a question


def _rows(doc, page, x0, top, bottom):
    """For each pixel row of a strip of the page: is there ink on it?"""
    ink = erase_qr(np.asarray(render(doc, page.index, (max(x0 - PAD, 0), top, page.width - 20, bottom))) < 160)
    ink = ink[:, ~ink.all(0)]  # a rule running down the whole strip is not content
    return ink.sum(1) >= 2


def raise_top(doc, page, y0, x0, ceiling=0):
    """A new top for a crop that starts in the middle of some ink, never above `ceiling`. Otherwise y0 unchanged."""
    top = max(y0 - REACH, ceiling, 0)
    if y0 - top < 3:
        return y0
    rows = _rows(doc, page, x0, top, min(y0 + 2, page.height))
    at = min(int((y0 - top) * SCALE), len(rows) - 1)
    if not rows[max(at - 1, 0):at + 2].any():
        return y0
    white = 0
    for r in range(at, -1, -1):
        white = 0 if rows[r] else white + 1
        if white >= 8:
            if (at - r) / SCALE <= 3:
                return y0
            ink = r + white
            while r > 0 and not rows[r - 1]:
                r -= 1
            return top + max(r + 3, ink - AIR * SCALE) / SCALE  # inside the gap, so a second run changes nothing
    return y0  # no clear gap: leave it for a person


def lower_bottom(doc, page, y1, x0, limit):
    """A new bottom for a crop that ends in the middle of some ink, never past `limit`."""
    end = min(limit, y1 + 50)
    if end - y1 < 3:
        return y1
    rows = _rows(doc, page, x0, y1 - 2, end)
    if not rows[:int(3 * SCALE)].any():
        return y1
    white = 0
    for r, has in enumerate(rows):
        white = 0 if has else white + 1
        if white >= 10:
            return max(y1, y1 - 2 + (r - white + 7) / SCALE)
    return y1


def repeated_images(doc):
    """Pictures drawn on three or more pages: watermarks and logos, not figures."""
    seen = {}
    for page in doc:
        for ref in {im[0] for im in page.get_images()}:
            seen[ref] = seen.get(ref, 0) + 1
    return {ref for ref, n in seen.items() if n >= 3}


def figure_bottom(doc, page, y1, limit, common=frozenset()):
    """The bottom of a figure between y1 and limit, or None when that strip holds no figure."""
    raw = doc[page.index]
    strip = pymupdf.Rect(0, y1 + 1, page.width, limit - 1)
    if page.scanned or strip.height < 20:
        return None  # a scan is one picture: there is nothing to tell a figure from
    shapes = []
    for d in raw.get_drawings():
        r = d["rect"]
        pale = d.get("fill") and min(d["fill"]) > 0.85 and not d.get("color")
        if r.y0 >= y1 - 2 and r.y1 <= limit and r.height >= 4 and r.width <= page.width * 0.9 and not pale:
            shapes.append(r)
    # A picture is often stored as a stack of thin strips: join the ones that touch before measuring.
    pictures = []
    for r in sorted((pymupdf.Rect(im["bbox"]) for im in raw.get_image_info(xrefs=True) if im["xref"] not in common), key=lambda r: r.y0):
        if pictures and r.y0 <= pictures[-1].y1 + 3 and r.x0 < pictures[-1].x1 and r.x1 > pictures[-1].x0:
            pictures[-1] |= r
        else:
            pictures.append(r)
    pictures = [r for r in pictures if r.y0 >= y1 - 2 and r.y1 <= limit and r.height >= 30 and r.width < page.width * 0.9
                and not (abs(r.width - r.height) < 6 and r.width < 60)]  # a small square is a QR code
    if len(shapes) < 3 and not pictures:
        return None
    low, high = min(r.y0 for r in shapes + pictures), max(r.y1 for r in shapes + pictures)
    if high - low < 20:
        return None
    for l in page.lines:  # labels beside the figure are text: take the ones level with it
        if l.y0 >= low - 12 and l.y1 <= high + 16 and l.y1 < limit:
            high = max(high, l.y1)
    return min(high + AIR, limit - 1)


def repair(doc, regions, chain, by_index, x0, profile):
    """All three fixes, for every question of a paper. Neighbours that touch keep sharing one edge."""
    common = repeated_images(doc)
    for k, r in enumerate(regions):
        if not r:
            continue
        page, old = r[0][0], r[0][1]
        before = [a.y for a in chain[:k] if a.page == page]
        new = raise_top(doc, by_index[page], old, x0, max(before) + 8 if before else 0)
        if new != old:
            r[0][1] = new
            if k and regions[k - 1] and regions[k - 1][-1][0] == page and abs(regions[k - 1][-1][2] - old) < 3:
                regions[k - 1][-1][2] = new
                # At the top of a page, that piece may have held nothing but the first line of this question.
                if new - regions[k - 1][-1][1] < 6 and len(regions[k - 1]) > 1:
                    regions[k - 1].pop()
    starts = [(r[0][0], r[0][1]) for r in regions if r]
    for r in regions:
        if not r:
            continue
        for piece in r:
            i, y0, y1 = piece
            page = by_index[i]
            later = [y for p, y in starts if p == i and y > y0 + 1]
            heads = [l.y0 - 2 for l in page.lines if l.y0 > y1 - 1 and (profile.section_re.match(l.text) or profile.heading_re.search(l.text))]
            limit = min([footer(page, profile) - 1, page.height * 0.95, *later, *heads])
            if limit - y1 < 3:
                continue
            piece[2] = figure_bottom(doc, page, y1, limit, common) or lower_bottom(doc, page, y1, x0, limit)
            piece[2] = max(piece[2], y1)
    return regions
