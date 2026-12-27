"""Cut one paper, or one marking scheme, into a folder of images plus a JSON file."""
import json
from pathlib import Path

from . import answers, checks, pdfs, questions, render
from .profile import Profile
from .repair import repair


def _split(regions, at):
    """The regions above and below the line that divides two choices: `at` is (page, top, bottom)."""
    page, top, bottom = at
    a, b = [], []
    for i, y0, y1 in regions:
        if (i, y1) <= (page, top):
            a.append([i, y0, y1])
        elif (i, y0) >= (page, top):
            b.append([i, y0, y1])
        else:
            a.append([i, y0, top - 2])
            b.append([i, bottom + 2, y1])
    return [[r for r in part if r[2] - r[1] > 12] for part in (a, b)]


def _save(out, name, record, images):
    """Write the images and the JSON. Only files named in the folder's old JSON are removed, never anything else."""
    old = out / name
    if old.exists():
        before = json.loads(old.read_text(encoding="utf-8"))
        for f in before.get("files", []):
            (out / Path(f).name).unlink(missing_ok=True)
    for f, img in images.items():
        img.save(out / f)
    old.write_text(json.dumps({**record, "files": sorted(images)}, indent=1, ensure_ascii=False), encoding="utf-8")
    return record


def _keep_old(out, name, problems):
    """A failing run never replaces an earlier good one."""
    old = out / name
    return bool(problems) and old.exists() and json.loads(old.read_text(encoding="utf-8")).get("ok")


def cut_paper(pdf, out, profile=None, fix_edges=True):
    """Cut a question paper. Returns the record written to out/paper.json."""
    profile, out = profile or Profile(), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    doc, pages = pdfs.load(pdf)
    by_index = {p.index: p for p in pages}
    keep, chain, sections = questions.anchors(pages, profile)
    marks, problems = checks.shape(len(chain), questions.section_starts(chain, sections), profile)
    x0 = min((a.x for a in chain), default=20)
    regions = [render.pieces(chain, k, keep, by_index, profile) for k in range(len(chain))]
    if fix_edges:
        regions = repair(doc, regions, chain, by_index, x0, profile)
    crops = [render.crop(doc, r, x0, by_index) if r else None for r in regions]
    texts = [render.text(r, by_index) for r in regions]
    problems += checks.crops(chain, crops, texts, regions, by_index, profile)

    rows, images = [], {}
    for a, img, text, r in zip(chain, crops, texts, regions):
        section, each = marks.get(a.num, (None, None))
        name = f"q{a.num:02d}"
        row = {"num": a.num, "section": section, "marks": each, "image": f"{name}.png", "text": text, "choices": [],
               "regions": [[i, round(y0, 1), round(y1, 1)] for i, y0, y1 in r]}
        if img is not None:
            images[row["image"]] = img
        lines = [(i, l.y0, l.y1) for i, y0, y1 in r for l in by_index[i].lines
                 if y0 <= l.y0 < y1 and l.x0 > by_index[i].width * 0.3 and profile.choice_re.match(l.text)]
        if len(lines) == 1 and section not in profile.whole_sections:
            halves = _split(r, lines[0])
            if all(halves):
                for tag, part in zip("ab", halves):
                    images[f"{name}{tag}.png"] = render.crop(doc, part, x0, by_index)
                    row["choices"].append({"choice": tag, "image": f"{name}{tag}.png", "text": render.text(part, by_index)})
        rows.append(row)
    record = {"ok": not problems, "problems": problems, "pages": len(pages), "scanned": any(p.scanned for p in keep), "questions": rows}
    return record if _keep_old(out, "paper.json", problems) else _save(out, "paper.json", record, images)


def cut_answers(pdf, out, expected=None, code=None, profile=None):
    """Cut a marking scheme into one image per answer. `expected` is the paper's number of questions."""
    profile, out = profile or Profile(), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    doc, pages = pdfs.load(pdf)
    by_index = {p.index: p for p in pages}
    mine = answers.pages_of_set(pages, code, profile)
    chain = answers.chain(mine, profile, expected)
    problems = [] if chain and (expected is None or len(chain) == expected) else [f"found {len(chain)} answers, expected {expected or 'some'}"]
    x0 = min((a.x for a in chain), default=20)
    rows, images = [], {}
    for k, a in enumerate(chain):
        r = render.pieces(chain, k, mine, by_index, profile, pad=2)
        img = render.table_row(render.crop(doc, r, x0, by_index)) if r else None
        if img is None or img.height < 15:
            problems.append(f"answer {a.num} is empty")
            continue
        name = f"a{a.num:02d}.png"
        images[name] = img
        rows.append({"num": a.num, "image": name, "text": render.text(r, by_index)})
    record = {"ok": not problems, "problems": problems, "answers": rows}
    return record if _keep_old(out, "answers.json", problems) else _save(out, "answers.json", record, images)
