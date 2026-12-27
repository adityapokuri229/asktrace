"""Write a small made-up question paper, and a marking scheme for two sets of it: python make_sample.py FOLDER"""
import sys
from pathlib import Path

import pymupdf

W, H = 595, 842
QUESTIONS = {
    "one": ["1. Which colour of light bends the most when it passes through a glass prism?",
            "2. What is the name of the force that pulls a falling apple to the ground?",
            "3. Find the sum of the first ten counting numbers and write the rule that you used."],
    "two": ["1. State which of these is a metal: chalk, iron, wood or glass.",
            "2. What is the name of the force that pulls a falling apple to the ground?",
            "3. Find the area of a square garden with a side of seven metres."],
}
OTHER = "Lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore et dolore magna aliqua"


def page(doc, number):
    p = doc.new_page(width=W, height=H)
    p.insert_text((W / 2 - 20, H - 30), f"Page {number} of 4", fontsize=9)
    return p


def write(p, x, y, text, size=11):
    p.insert_text((x, y), text, fontsize=size)


def paper(path, name):
    doc = pymupdf.open()
    p = page(doc, 1)
    write(p, 230, 80, f"SAMPLE PAPER  Set {name}", 13)
    write(p, 60, 120, "General instructions for the candidate:")
    for i, t in enumerate(["1. This paper has five questions and all of them are to be answered.",
                           "2. Write the number of the question in the margin of the answer book."]):
        write(p, 60, 145 + 20 * i, t)
    write(p, 260, 220, "SECTION A")
    q = QUESTIONS[name]
    write(p, 60, 260, q[0])
    write(p, 60, 310, q[1])
    # A tall fraction on the first line of question 3: it rises above the line that holds the number.
    write(p, 60, 400, q[2])
    write(p, 500, 388, "n + 1")
    p.draw_line((495, 395), (540, 395))
    write(p, 512, 408, "2")
    # The same page again in another language, as bilingual papers print it.
    p = page(doc, 2)
    write(p, 260, 80, "SECTION A")
    for i in range(3):
        write(p, 60, 120 + 60 * i, f"{i + 1}. {OTHER[:85]}")
        write(p, 75, 136 + 60 * i, OTHER[40:])
    p = page(doc, 3)
    write(p, 260, 80, "SECTION B")
    write(p, 60, 120, "4. (a) Explain why the sky is blue in the day and red in the evening.")
    write(p, 290, 160, "OR")
    write(p, 60, 200, "(b) Explain why a spoon in a glass of water looks bent to the eye.")
    write(p, 60, 270, "5. The figure is a picture of a ray of light at a mirror. Write what happens to it.")
    # A figure with no text, below the last line.
    p.draw_line((150, 420), (400, 420), width=2)
    p.draw_line((180, 320), (275, 420))
    p.draw_line((275, 420), (370, 320))
    p.draw_line((275, 420), (275, 310), dashes="[3] 0")
    p = page(doc, 4)
    write(p, 60, 80, "The same ray is now sent to the mirror from the other side. Explain what is the same")
    write(p, 60, 96, "and what is different, and show it in a figure.")
    doc.save(path)


def scheme(path):
    doc = pymupdf.open()
    for name in QUESTIONS:
        p = doc.new_page(width=W, height=H)
        write(p, 230, 50, f"MARKING SCHEME  Set {name}", 13)
        write(p, 60, 80, "1. Give full marks for any correct method.")
        write(p, 60, 98, "2. Do not take marks away twice for one mistake.")
        write(p, 45, 125, "Q. No.")
        write(p, 110, 125, "Expected answer")
        for i in range(5):
            y = 135 + 60 * i
            p.draw_rect((40, y, 555, y + 60))
            p.draw_line((95, y), (95, y + 60))
            write(p, 55, y + 22, str(i + 1))
            write(p, 110, y + 22, f"Made-up answer number {i + 1} for set {name}, in one line.")
    doc.save(path)


def main(folder):
    for name in QUESTIONS:
        d = Path(folder) / name
        d.mkdir(parents=True, exist_ok=True)
        paper(d / "paper.pdf", name)
        scheme(d / "answers.pdf")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "sample")
