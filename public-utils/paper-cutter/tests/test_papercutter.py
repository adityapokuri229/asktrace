"""Runs on the made-up paper from examples/make_sample.py. No real exam paper is needed, or included."""
import json
import shutil
import sys
from pathlib import Path

import numpy as np
import pymupdf
import pytest
from PIL import Image

HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE), str(HERE / "examples")]
import make_sample
from papercutter import Profile, cut_answers, cut_paper, repeats
from papercutter.questions import ocr_match
from papercutter.render import erase_qr

PROFILE = Profile.load(HERE / "examples/profile.json")


@pytest.fixture(scope="module")
def sample(tmp_path_factory):
    d = tmp_path_factory.mktemp("sample")
    make_sample.main(d)
    return d


@pytest.fixture(scope="module")
def cut(sample):
    for name in ("one", "two"):
        cut_paper(sample / name / "paper.pdf", sample / "out" / name, PROFILE)
    return sample / "out"


def rows(folder):
    return {r["num"]: r for r in json.loads((folder / "paper.json").read_text())["questions"]}


def test_every_question_once(cut):
    record = json.loads((cut / "one/paper.json").read_text())
    assert record["ok"], record["problems"]
    assert [r["num"] for r in record["questions"]] == [1, 2, 3, 4, 5]
    assert [r["marks"] for r in record["questions"]] == [1, 1, 1, 4, 4]
    assert "prism" in record["questions"][0]["text"]  # not the instruction that is also numbered 1


def test_other_language_is_left_out(cut):
    assert not any("ipsum" in r["text"] for r in rows(cut / "one").values())


def test_two_choices(cut):
    q = rows(cut / "one")[4]
    assert [c["choice"] for c in q["choices"]] == ["a", "b"]
    assert "sky" in q["choices"][0]["text"] and "spoon" in q["choices"][1]["text"] and "spoon" not in q["choices"][0]["text"]


def test_figure_and_next_page_are_kept(cut):
    regions = rows(cut / "one")[5]["regions"]
    assert [r[0] for r in regions] == [2, 3]
    assert regions[0][2] > 420  # the mirror line at the bottom of the figure


def test_tall_first_line_is_kept(sample, cut):
    plain = cut_paper(sample / "one/paper.pdf", sample / "plain", PROFILE, fix_edges=False)
    fixed = rows(cut / "one")
    assert fixed[3]["regions"][0][1] < 379 < plain["questions"][2]["regions"][0][1]  # the top of "n + 1"
    assert fixed[2]["regions"][0][2] == fixed[3]["regions"][0][1]


def test_tall_first_line_at_the_top_of_a_page_goes_to_its_own_question(tmp_path):
    doc = pymupdf.open()
    p = doc.new_page(width=595, height=842)
    p.insert_text((60, 700), "1. Explain in one line why the moon is not seen on every night of the month.")
    p = doc.new_page(width=595, height=842)
    p.insert_text((500, 88), "n + 1")
    p.draw_line((495, 95), (540, 95))
    p.insert_text((512, 108), "2")
    p.insert_text((60, 100), "2. Find the sum of the first ten numbers and write the rule that is used:")
    doc.save(tmp_path / "p.pdf")
    q = cut_paper(tmp_path / "p.pdf", tmp_path / "out")["questions"]
    assert [r[0] for r in q[0]["regions"]] == [0] and q[1]["regions"][0][1] < 79


def test_answers_of_one_set(sample):
    for name in ("one", "two"):
        r = cut_answers(sample / "one/answers.pdf", sample / "scheme" / name, 5, name, PROFILE)
        assert r["ok"], r["problems"]
        assert all(f"set {name}" in a["text"] for a in r["answers"])
    assert not cut_answers(sample / "one/answers.pdf", sample / "scheme/none", 5, "nine", PROFILE)["ok"]


def test_repeats(cut):
    groups = repeats.find(cut)
    assert [{"paper": "one", "num": 2}, {"paper": "two", "num": 2}] in groups
    assert not any(g[0]["num"] in (1, 3) for g in groups)


def test_a_bad_run_keeps_the_good_one_and_other_files(sample, tmp_path):
    cut_paper(sample / "one/paper.pdf", tmp_path, PROFILE)
    (tmp_path / "q-notes.png").write_bytes(b"mine")
    before = (tmp_path / "paper.json").read_text()
    assert not cut_paper(sample / "one/paper.pdf", tmp_path, Profile(shapes={9: [["A", 9, 1]]}))["ok"]
    assert (tmp_path / "paper.json").read_text() == before
    cut_paper(sample / "two/paper.pdf", tmp_path, PROFILE)
    assert (tmp_path / "q-notes.png").read_bytes() == b"mine"


def test_empty_file(tmp_path):
    doc = pymupdf.open()
    doc.new_page()
    doc.save(tmp_path / "blank.pdf")
    assert cut_paper(tmp_path / "blank.pdf", tmp_path / "out")["problems"] == ["no question numbers found"]


def test_unknown_setting_is_named(tmp_path):
    (tmp_path / "p.json").write_text('{"shape": {}}')
    with pytest.raises(ValueError, match="shape"):
        Profile.load(tmp_path / "p.json")


def test_ocr_match():
    assert ocr_match(38, 3) and ocr_match(382, 32) and not ocr_match(4, 3)


def test_qr_codes_go_and_text_stays():
    ink = np.zeros((200, 400), bool)
    rng = np.random.default_rng(1)
    ink[20:100, 300:380] = np.kron(rng.random((20, 20)) < 0.6, np.ones((4, 4))).astype(bool)
    ink[150:160, 20:200:6] = True
    out = erase_qr(ink)
    assert not out[20:100, 300:380].any() and out[150:160, 20:200].any()


@pytest.mark.skipif(not shutil.which("tesseract"), reason="needs Tesseract")
def test_scanned_paper(sample, tmp_path):
    scan = pymupdf.open()
    for page in pymupdf.open(sample / "one/paper.pdf"):
        p = scan.new_page(width=page.rect.width, height=page.rect.height)
        p.insert_image(p.rect, stream=page.get_pixmap(dpi=200).tobytes("png"))
    scan.save(tmp_path / "scan.pdf")
    r = cut_paper(tmp_path / "scan.pdf", tmp_path / "out", PROFILE)
    assert r["scanned"] and [q["num"] for q in r["questions"]] == [1, 2, 3, 4, 5], r["problems"]
    assert Image.open(tmp_path / "out/q05.png").height > 100
