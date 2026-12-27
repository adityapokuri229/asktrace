"""What is on a page: which language it is in, and which lines are content rather than header or footer."""
import re


def language_score(page, profile):
    """Share of common words of the wanted language. 0 for a page in the other script."""
    text = " ".join(l.text for l in page.lines)
    if profile.other_re:
        other = len(profile.other_re.findall(text))
        if other > 0.2 * max(1, len(re.findall(r"[A-Za-z]", text)) + other):
            return 0.0
    words = re.findall(r"[^\W\d_]+", text)
    return sum(w.lower() in profile._words for w in words) / len(words) if len(words) >= 15 else 0.0


def right_language(page, profile):
    return not profile.stopwords or language_score(page, profile) > profile.min_score


def footer(page, profile):
    """Top of the page's footer, or the bottom of the page."""
    feet = [l.y0 for l in page.lines if l.y0 > page.height * 0.75 and profile.furniture_re.search(l.text)]
    return min(feet) - 1 if feet else page.height


def body(page, profile):
    """The lines that are paper content: no running header, footer or page number."""
    top, bottom = page.height * 0.04, page.height * 0.95
    feet = [l.y0 for l in page.lines if l.y0 > page.height * 0.75 and profile.furniture_re.search(l.text)]
    heads = [l.y1 for l in page.lines if l.y1 < page.height * 0.1 and profile.furniture_re.search(l.text)]
    if feet:
        bottom = min(bottom, min(feet) - 3)
    if heads:
        top = max(top, max(heads) + 1)
    return [l for l in page.lines if top <= l.y0 and l.y1 <= bottom + 3
            and not profile.junk_re.match(l.text.strip()) and not _qr_noise(l, page)]


def _qr_noise(line, page):
    """OCR reads a QR code as short junk ("OFO|") near the bottom of the page."""
    t = line.text.strip()
    return page.scanned and line.y0 > page.height * 0.75 and len(t) <= 8 and not re.search(r"[a-z]{3}|\d", t)


def section_of(line, profile):
    m = profile.section_re.match(line.text) if len(line.text) < 30 else None
    return m.group(1).upper() if m else None
