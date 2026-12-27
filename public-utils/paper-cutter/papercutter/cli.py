"""python -m papercutter paper|folder|repeats ..."""
import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from . import repeats
from .cut import cut_answers, cut_paper
from .profile import Profile


def _one(job):
    paper, answers, out, code, settings, fix = job
    profile = Profile.load(settings) if settings else Profile()
    try:
        r = cut_paper(paper, out, profile, fix)
        n, problems, m = len(r["questions"]), list(r["problems"]), 0
        if answers and n:
            s = cut_answers(answers, out, n, code, profile)
            m = len(s["answers"])
            problems += [f"answers: {p}" for p in s["problems"]]
        return n, m, problems
    except Exception as e:  # one broken file must not stop the rest
        return 0, 0, [f"{type(e).__name__}: {e}"]


def _report(name, result):
    n, m, problems = result
    print(f"{name:<32}{n:>4} questions{m:>5} answers  {'ok' if not problems else 'LOOK: ' + '; '.join(problems)[:140]}", flush=True)
    return not problems


def main(argv=None):
    p = argparse.ArgumentParser(prog="papercutter", description="Cut question papers into one image per question.")
    sub = p.add_subparsers(dest="do", required=True)
    one = sub.add_parser("paper", help="cut one paper")
    one.add_argument("pdf")
    one.add_argument("--answers", help="its marking scheme")
    one.add_argument("--code", help="which set to read in a scheme that covers several")
    many = sub.add_parser("folder", help="cut every <anything>/paper.pdf under a folder, with answers.pdf beside it if there is one")
    many.add_argument("root")
    many.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) // 2))
    for s in (one, many):
        s.add_argument("-o", "--out", required=True)
        s.add_argument("--profile", help="a JSON file of settings for your papers")
        s.add_argument("--no-repair", action="store_true", help="cut by the text only, without looking at the ink")
    rep = sub.add_parser("repeats", help="list questions that appear in more than one cut paper")
    rep.add_argument("root")
    a = p.parse_args(argv)
    if a.do == "repeats":
        print(json.dumps(repeats.find(a.root), indent=1))
        return
    if a.profile:
        Profile.load(a.profile)  # a mistake in the settings should stop here, not once per paper
    if a.do == "paper":
        sys.exit(not _report(Path(a.pdf).name, _one((a.pdf, a.answers, a.out, a.code, a.profile, not a.no_repair))))
    root, jobs, names = Path(a.root), [], []
    for pdf in sorted(root.rglob("paper.pdf")):
        d = pdf.parent
        scheme = d / "answers.pdf"
        names.append(d.relative_to(root).as_posix())
        jobs.append((pdf, scheme if scheme.exists() else None, Path(a.out) / names[-1], d.name, a.profile, not a.no_repair))
    with ProcessPoolExecutor(max_workers=a.jobs) as pool:
        good = sum(_report(n, r) for n, r in zip(names, pool.map(_one, jobs)))
    print(f"{good} of {len(jobs)} papers cut cleanly")
    sys.exit(good != len(jobs))
