"""Mechanical checks on a cut paper. A paper with any problem is reported, so a person can look at it."""
import re


def shape(count, starts, profile):
    """Marks per question, and what does not fit the expected shape."""
    if not profile.shapes:
        return {}, []
    marks, expected = profile.layout(count)
    if not marks:
        return {}, [f"{count} questions matches no known paper shape"]
    return marks, [f"section {name} starts at Q{q}, expected Q{expected.get(name)}" for name, q in starts.items() if expected.get(name) != q]


def crops(chain, images, texts, regions, by_index, profile):
    if not chain:
        return ["no question numbers found"]
    bad = []
    for a, img, text, region in zip(chain, images, texts, regions):
        if img is None or img.height < 40:
            bad.append(f"Q{a.num} is empty")
        if len(region) > 3:
            bad.append(f"Q{a.num} runs over {len(region)} pages")
        if len(text) < 15:
            bad.append(f"Q{a.num} has no text")
        following = re.compile(rf"^\s*{a.num + 1}\s?[.,]\s")
        for i, y0, y1 in region:
            page = by_index[i]
            for l in page.lines:
                if y0 + 8 < l.y0 < y1 - 2 and abs(l.x0 - a.x) < 14 and following.match(l.text):
                    bad.append(f"Q{a.num} also holds Q{a.num + 1}")
                if y0 < l.y0 < y1 - 2 and l.y0 > page.height * 0.85 and profile.furniture_re.search(l.text):
                    bad.append(f"Q{a.num} holds a footer")
    return sorted(set(bad))
