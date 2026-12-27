"""Find the same question printed in different papers: first by its words, then by its looks."""
import json
import re
from pathlib import Path

import numpy as np
from PIL import Image

# Average grey difference (0-255) below which two crops are the same print. Short questions that differ in one or two
# symbols start to match a little above 2, so do not raise it without looking at the pairs.
LIMIT = 2.0


def words(row):
    """The question's words without its own number and marks."""
    drop = {str(row["num"]), str(row.get("marks") or "")}
    return " ".join(t for t in re.sub(r"[\W_]+", " ", row["text"].lower()).split() if t not in drop)


def look(path):
    """The crop without its number column and margins, and its height for a width of 1."""
    a = np.asarray(Image.open(path).convert("L"))
    a = a[:, int(a.shape[1] * 0.09):]
    rows, cols = np.where((a < 200).any(1))[0], np.where((a < 200).any(0))[0]
    if not len(rows):
        return None
    a = a[rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1]
    return a.shape[0] / a.shape[1], a


def difference(x, y):
    (rx, a), (ry, b) = x, y
    if abs(rx - ry) / max(rx, ry) > 0.06:
        return 255.0
    size = (300, max(8, int(300 * min(rx, ry))))
    a, b = (np.asarray(Image.fromarray(i).resize(size), dtype=np.float32) for i in (a, b))
    return float(np.abs(a - b).mean())


def find(root):
    """Groups of the same question under `root`: [[{"paper", "num"}, ...], ...]. Changes nothing."""
    root, items = Path(root), []
    for f in sorted(root.rglob("paper.json")):
        for row in json.loads(f.read_text(encoding="utf-8"))["questions"]:
            image = f.parent / row["image"]
            if image.exists():
                items.append({"paper": f.parent.relative_to(root).as_posix(), "num": row["num"], "marks": row.get("marks"),
                              "words": words(row), "look": look(image)})
    groups = []
    for it in items:
        for g in groups:
            first = g[0]
            if it["marks"] != first["marks"] or any(it["paper"] == o["paper"] for o in g):
                continue
            # Exactly the same words: one changed value or word makes it a different question.
            same_words = len(it["words"]) >= 25 and it["words"] == first["words"]
            if same_words or (it["look"] and first["look"] and difference(it["look"], first["look"]) < LIMIT):
                g.append(it)
                break
        else:
            groups.append([it])
    return [[{"paper": i["paper"], "num": i["num"]} for i in g] for g in groups if len(g) > 1]
