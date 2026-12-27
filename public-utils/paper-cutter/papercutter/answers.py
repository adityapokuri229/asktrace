"""Where each answer starts in a marking scheme. One file often covers several sets of the same paper."""
import re
from collections import Counter

from .pdfs import Line
from .questions import Anchor, ocr_match

# Answer tables often give a bare number ("1") in their question column.
NUM = re.compile(r"^\s*(?:Q\.?\s*)?(\d{1,3})(?:\s?\([a-e]\))?(?:\s?[.,](?:\s|$|\([a-e]\))|\s*$|\s*\|)")
DOTTED = re.compile(r"^\s*(?:Q\.?\s*)?\d{1,3}(?:\s?\([a-e]\))?\s?[.,]")


def pages_of_set(pages, code, profile):
    """The pages of one set: from the first page naming its code up to the first page naming a later one."""
    if not code:
        return pages
    starts = {}
    for p in pages:
        for m in profile.set_code_re.finditer("\n".join(l.text for l in p.lines[:12] + p.lines[-6:])):
            starts.setdefault("-".join(m.groups()).lower(), p.index)
    begin = starts.get(code.lower())
    if begin is None:
        return pages if len(starts) < 2 else []  # a scheme for one set only, or the wrong file
    end = min((i for i in starts.values() if i > begin), default=len(pages))
    return [p for p in pages if begin <= p.index < end]


def chain(pages, profile, expected=None):
    """The longest run 1..N of numbers in the left column. Numbered instructions make a shorter one."""
    found = [(p, l, int(m[1])) for p in pages for l in p.lines if (m := NUM.match(l.text)) and l.x0 < p.width * 0.25]
    begin = next((p.index for p in pages for l in p.lines if profile.answers_start_re.match(l.text)), None)
    if begin is not None:
        found = [f for f in found if f[0].index >= begin]
    layer = {p.index for p, l, _ in found if not l.ocr}
    found, moved = _fill_from_ocr(found, layer)

    # The question column: the usual leftmost number across pages. Scans shift, so they may use their own.
    columns = {}
    for p, l, _ in found:
        if id(l) in moved:
            continue
        c = columns.setdefault(p.index, {"dot": [], "all": []})
        c["all"].append(l.x0)
        if DOTTED.match(l.text):
            c["dot"].append(l.x0)
    lefts = {i: min(c["dot"] or c["all"]) for i, c in columns.items()}
    common = 0
    if lefts:
        mode = Counter(round(x / 8) for x in lefts.values()).most_common(1)[0][0]
        same = sorted(x for x in lefts.values() if round(x / 8) == mode)
        common = same[len(same) // 2]

    def in_column(f):
        i, x = f[0].index, f[1].x0
        own = lefts.get(i, common)
        return abs(x - common) <= 22 or (abs(x - own) <= 14 and (i not in layer or bool(columns.get(i, {"dot": []})["dot"])))

    found = [f for f in found if in_column(f)]
    best = []
    for s in reversed(range(len(found))):  # latest "1" first: answers come after the instructions
        if found[s][2] != 1:
            continue
        run, want = [], 1
        for p, l, n in found[s:]:
            if ocr_match(n, want) if l.ocr else n == want:
                run.append(Anchor(p.index, l.y0, l.x0, want))
                want += 1
        if expected and len(run) == expected:
            return run
        if len(run) > len(best):
            best = run
    return best


def _fill_from_ocr(found, layer):
    """On a scan with typed numbers laid over it, trust the typed ones and let OCR fill a number they miss."""
    keep, moved = [], set()
    for p, l, n in found:
        if not (p.index in layer and l.ocr):
            keep.append((p, l, n))
            continue
        here = [(t, k) for q, t, k in found if q is p]
        pairs = [(o, t) for o, m in here if o.ocr for t, k in here if not t.ocr and k == m and abs(o.y0 - t.y0) < 20]
        if pairs and n not in {k for t, k in here if not t.ocr} and abs(l.x0 - pairs[0][0].x0) <= 14:
            shift = pairs[0][0].x0 - pairs[0][1].x0
            keep.append((p, Line(l.x0 - shift, l.y0, l.x1 - shift, l.y1, l.text), n))
            moved.add(id(keep[-1][1]))
    return keep, moved
