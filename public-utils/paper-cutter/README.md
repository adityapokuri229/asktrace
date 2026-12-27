# paper-cutter

Cuts a printed question paper (PDF) into one clean image per question, exactly as printed, and does the same for its marking scheme. It uses rules only: no AI, and nothing leaves your computer.

It handles what makes exam papers hard:

- **Scans**, read with Tesseract, including numbers OCR drops or misreads
- **Two languages** in one file: it keeps the one you want
- **Questions that run over a page**, with headers, footers and QR codes removed
- **"OR" questions**, saved whole and as two separate choices
- **Tall fractions, matrices and figures** at the edge of a question, found by looking at the ink on the page
- **Marking schemes that cover several sets**, matched to the right one
- **The same question in different papers**, found by its words and by its looks

Every paper is checked afterwards. Anything that looks wrong is reported instead of passed off as fine, and a bad run never replaces an earlier good one.

## Try it

```bash
pip install .
```

```bash
python examples/make_sample.py sample
```

```bash
papercutter folder sample -o out --profile examples/profile.json
```

This makes two made-up papers and cuts them. Scans also need [Tesseract](https://tesseract-ocr.github.io).

## Your own papers

```bash
papercutter paper my-paper.pdf --answers my-scheme.pdf -o out --profile my-board.json
```

```bash
papercutter repeats out
```

`folder` expects `anything/paper.pdf`, with `answers.pdf` beside it if you have one. You get `q01.png`, `a01.png` and so on, plus `paper.json` and `answers.json` with the text, marks and position of each.

**The profile** tells it how your board prints papers. Leave out anything you don't need.

| Setting | Meaning |
|:--|:--|
| `shapes` | Questions in the paper → sections as `[name, how many, marks each]`. Gives marks, and catches missed questions |
| `stopwords`, `other_script` | Common words of the language to keep, and the characters of the other one |
| `section`, `first_section` | What a section heading looks like, and which comes first |
| `heading` | Titles and instructions between questions, so they don't stick to the question above |
| `furniture`, `junk` | Text that marks a header or footer, and lines to ignore |
| `choice`, `whole_sections` | The "OR" line, and sections where it should not split a question |
| `set_code`, `answers_start` | How a scheme names its set, and the heading above its answers |

All but the word lists and shapes are regular expressions. The defaults are in `papercutter/profile.py`.

## How it works

`pdfs` reads each page as lines with positions → `questions` finds the numbers 1, 2, 3… in the left column → `render` crops from one number to the next → `repair` fixes the edges → `checks` looks for mistakes.

## Good to know

- A normal paper takes a few seconds. A fully scanned one can take a few minutes.
- It expects numbered questions in one column. Two-column papers are not supported.
- Look through the results before you rely on them. Rules get most papers right, not all.
- Exam papers belong to whoever set them. Check that you may use yours.
- It uses [PyMuPDF](https://pymupdf.readthedocs.io), which has its own licence (AGPL or commercial). Check that it suits your project.

```bash
pip install ".[test]" && pytest
```
