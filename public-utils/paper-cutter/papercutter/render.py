"""Crop a question from its number to the next one, across pages, and join the pieces into one image."""
import numpy as np
from PIL import Image
from scipy import ndimage

from .layout import body, footer, section_of
from .pdfs import render

PAD = 6  # points of air above a question's first line


def pieces(chain, k, keep, by_index, profile, pad=PAD):
    """[page index, top, bottom] for question k (0-based). Answer tables pass a small pad: their rows are tight."""
    a = chain[k]
    after = chain[k + 1] if k + 1 < len(chain) else None
    order = [p.index for p in keep]
    stop = order.index(after.page) if after else len(order) - 1
    out = []
    for i in order[order.index(a.page):stop + 1]:
        page = by_index[i]
        lines = body(page, profile)
        if not lines:
            continue
        top = a.y - pad if i == a.page else min(l.y0 for l in lines) - PAD
        end = after.y - pad if after and i == after.page else max(l.y1 for l in lines) + PAD
        end = min(end, footer(page, profile))
        low = a.y + 8 if i == a.page else top + PAD  # a heading level with the number belongs above it
        heads = [l.y0 for l in lines if low <= l.y0 < end
                 and (section_of(l, profile) or (len(l.text) < 140 and profile.heading_re.search(l.text)))]
        if heads:
            end = min(heads) - PAD
        # Keep a piece only if a line of text sits in it, not just a sliver above a heading.
        if end - top > 6 and any(l.y0 < end and l.y1 > top + PAD for l in lines):
            out.append([i, top, end])
        if heads:
            break
    return out


def erase_qr(ink):
    """Remove QR codes: blobs that are dense (about half ink, where text is under a quarter) and roughly square."""
    if not ink.size:
        return ink
    blobs, _ = ndimage.label(ndimage.binary_dilation(ink, iterations=3))
    for box in ndimage.find_objects(blobs):
        h, w = box[0].stop - box[0].start, box[1].stop - box[1].start
        fill = ink[box].mean()
        if box[0].start == 0 and h < 14 and 25 <= w <= 170 and 0.3 < fill < 0.8:
            ink[box] = False  # the last sliver of a code sitting just above the question
            continue
        if not (14 <= h <= 170 and 14 <= w <= 170):
            continue
        at_edge = box[0].start == 0 or box[0].stop == ink.shape[0] or box[1].stop == ink.shape[1]
        if 0.45 < fill < 0.8 and ((h >= 30 and w >= 30 and 0.6 <= w / h <= 1.6) or (at_edge and w >= 50)):
            ink[box] = False
    return ink


def drop_tail_marks(ink):
    """Remove a stray mark or a code left alone under the last line."""
    rows = ink.any(1)
    while rows.any():
        last = np.where(rows)[0][-1]
        start = gap = 0
        for r in range(last, -1, -1):  # up to the nearest 15-row white gap
            gap = 0 if rows[r] else gap + 1
            if gap >= 15:
                start = r + gap
                break
        block = ink[start:last + 1]
        cols = np.where(block.any(0))[0]
        h, w = block.shape[0], cols[-1] - cols[0] + 1
        code = 30 <= h <= 160 and 0.7 <= w / h <= 1.4 and block[:, cols[0]:cols[-1] + 1].mean() > 0.3
        if start == 0 or not (code or (h < 20 and w < 40)):
            break
        ink[start:last + 1] = False
        rows = ink.any(1)
    return ink


def trim(img, margin=10):
    """Cut the white border off, after removing codes and stray marks."""
    grey = np.asarray(img)
    ink = drop_tail_marks(erase_qr(grey < 200))
    rows, cols = np.where(ink.any(1))[0], np.where(ink.any(0))[0]
    if not len(rows):
        return img
    clean = Image.fromarray(np.where(ink | (grey >= 200), grey, 255).astype(np.uint8))
    return clean.crop((max(cols[0] - margin, 0), max(rows[0] - margin, 0),
                       min(cols[-1] + margin, img.width), min(rows[-1] + margin, img.height)))


def crop(doc, regions, x0, by_index):
    parts = []
    for i, y0, y1 in regions:
        page = by_index[i]
        parts.append(trim(render(doc, i, (max(x0 - PAD, 0), max(y0, 0), page.width - 20, min(y1, page.height)))))
    out = Image.new("L", (max(p.width for p in parts), sum(p.height for p in parts) + 16 * (len(parts) - 1)), 255)
    y = 0
    for p in parts:
        out.paste(p, (0, y))
        y += p.height + 16
    return out


def text(regions, by_index):
    return " ".join(l.text for i, y0, y1 in regions for l in by_index[i].lines if y0 <= l.y0 < y1)


def table_row(img, edge=40):
    """Trim an answer to its table row: drop slivers of the rows above and below, outside the ruled lines."""
    ink = np.asarray(img) < 128
    h = ink.shape[0]
    edge = min(edge, h // 3)
    rules = [y for y in range(h) if ink[y].mean() > 0.85]
    top = max((y for y in rules if y < edge), default=0)
    low = min((y + 1 for y in rules if y > h - edge), default=h)
    return img.crop((0, top, img.width, low)) if low - top > 10 else img
