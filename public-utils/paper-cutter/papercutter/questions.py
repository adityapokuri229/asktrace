"""Where each question starts: the left column of numbers "1.", "2.", ... taken strictly in order."""
import re
from collections import Counter
from dataclasses import dataclass

from .layout import body, language_score, right_language, section_of

NUM = re.compile(r"^\s*(\d{1,3})\s?[.,](?:\s|$)")
# OCR sometimes drops the dot ("11 Find the"). On scanned lines a bare number is a candidate, taken only when it is
# exactly the next number and sits in the question column.
LOOSE = re.compile(r"^\s*(\d{1,2})\s+\S")


@dataclass
class Anchor:
    page: int
    y: float
    x: float
    num: int


def ocr_match(got, want):
    """OCR sometimes adds one digit ("3." read as "38."): accept it if dropping one digit gives the wanted number."""
    a, b = str(got), str(want)
    return a == b or (len(a) == len(b) + 1 and any(a[:i] + a[i + 1:] == b for i in range(len(a))))


def _right_pages(pages, profile):
    keep = [p for p in pages if right_language(p, profile)]
    if not profile.stopwords:
        return keep
    # A page full of formulas can score below the cut-off. When two facing pages carry the same question numbers
    # (a page and its translation), keep the better one of the pair.
    nums = {p.index: {int(m[1]) for l in body(p, profile) if l.x0 < p.width * 0.3 and (m := NUM.match(l.text))} for p in pages}
    score = {p.index: language_score(p, profile) for p in pages}
    have = {p.index for p in keep}
    for p in pages:
        i = p.index
        if i in have or not nums[i] or score[i] < 0.08:
            continue
        if any(j in nums and nums[j] == nums[i] and j not in have and score[j] < score[i] for j in (i - 1, i + 1)):
            keep.append(p)
            have.add(i)
    return sorted(keep, key=lambda p: p.index)


def anchors(pages, profile):
    """(pages to read, the questions in order, section headings as (page, y, name))"""
    keep = _right_pages(pages, profile)
    lines = [(p, l) for p in keep for l in body(p, profile)]
    found = [(p, l, int(m[1])) for p, l in lines if (m := NUM.match(l.text))]
    loose = [(p, l, int(m[1])) for p, l in lines if l.ocr and not NUM.match(l.text) and (m := LOOSE.match(l.text))]
    sections = [(p.index, l.y0, s) for p, l in lines if (s := section_of(l, profile))]
    if not found:
        return keep, [], sections
    # Numbered instructions come before the first section: start counting after its heading.
    first = next(((page, y) for page, y, name in sections if name == profile.first_section), (-1, 0))
    found = [f for f in found if (f[0].index, f[1].y0) > first]

    # A translated page can still pass the language test and repeat its neighbour's numbers: drop the weaker twin.
    if profile.stopwords:
        where = {}
        for p, _, n in found:
            where.setdefault(n, set()).add(p.index)
        score = {p.index: language_score(p, profile) for p in keep}
        twin = lambda f: any(j in where[f[2]] and score[j] > score[f[0].index] for j in (f[0].index - 1, f[0].index + 1))
        votes = {}
        for f in found:
            votes.setdefault(f[0].index, []).append(twin(f))
        weak = {i for i, t in votes.items() if sum(t) >= 0.7 * len(t)}  # not all: OCR can misread a number
        keep = [p for p in keep if p.index not in weak]
        found = [f for f in found if not twin(f)]

    # Scans shift from page to page, so the number column is found per page.
    xs = {}
    for p, l, _ in found:
        if l.x0 < p.width * 0.3:  # numbers inside a question sit further right and must not vote
            xs.setdefault(p.index, []).append(l.x0)
    column = {i: Counter(round(x / 6) for x in v).most_common(1)[0][0] * 6 if len(v) > 2 else min(v) for i, v in xs.items()}
    order = {p.index: k for k, p in enumerate(keep)}
    strict = {id(l) for _, l, _ in found}
    both = [f for f in found + loose if f[0].index in order and (f[0].index, f[1].y0) > first]
    both.sort(key=lambda f: (order[f[0].index], f[1].y0))
    chain, want = [], 1
    for p, l, n in both:
        if p.index not in column or abs(l.x0 - column[p.index]) > 14:
            continue
        if ocr_match(n, want) if (id(l) in strict and l.ocr) else n == want:
            chain.append(Anchor(p.index, l.y0, l.x0, want))
            want += 1
    return keep, chain, sections


def section_starts(chain, sections):
    """The number of the first question after each section heading."""
    out = {}
    for page, y, name in sections:
        after = next((a.num for a in chain if (a.page, a.y) > (page, y)), None)
        if name not in out and after:
            out[name] = after
    return out
