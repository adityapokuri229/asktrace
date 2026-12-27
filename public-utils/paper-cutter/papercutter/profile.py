"""Everything that differs between one exam board's papers and another's. The rest of the code knows no board."""
import json
import re
from dataclasses import dataclass, field, fields
from pathlib import Path

FLAGS = re.I


@dataclass
class Profile:
    # --- language: only needed when the same questions are printed twice, in two languages ---
    stopwords: list[str] = field(default_factory=list)  # common words of the language to keep; empty = keep every page
    other_script: str = ""        # characters of the other language, e.g. "[\\u0900-\\u097f]"
    min_score: float = 0.18       # share of stopwords that makes a page the right language

    # --- page furniture: never part of a question ---
    furniture: str = r"P\.?\s?T\.?\s?O\b|\bPage\s+\d+|\bTurn over\b"           # marks the running header or footer
    junk: str = r"P\.?\s?T\.?\s?O\.?|\d{1,3}|Page \d+.*|\*+|\(\d+\)"           # a whole line that is nothing else
    section: str = r"^\s*SECTION\s*[-–—]?\s*([A-Z])\b"                       # group 1 is the section's name
    first_section: str = "A"      # numbered instructions sit above it, so counting starts there
    heading: str = r"^\W*case[\s\-–—]*stud(y|ies)\b.{0,28}$|^\W*this\s+section\s+(comprises|contains|has|consists)\b"
    choice: str = r"^\W*OR\W*$"   # a line that splits one question into two choices

    # --- expected shape: number of questions -> [[section, how many, marks each], ...] ---
    shapes: dict = field(default_factory=dict)
    whole_sections: list[str] = field(default_factory=list)  # sections whose inner "OR" stays in one image

    # --- marking schemes that hold several sets in one file ---
    set_code: str = r"\bSet\s*[-–:]?\s*(\w+)\b"  # the groups, joined with "-", name the set
    answers_start: str = r"^\s*(Q\.?\s*No\.?|Sol\.|Solution\s*:?|S\.?\s*No\.?|Answers?)\s*$|^\s*Q\.?\s*No\.?\s"

    def __post_init__(self):
        self.shapes = {int(n): rows for n, rows in self.shapes.items()}
        self._words = {w.lower() for w in self.stopwords}
        for name in ("furniture", "section", "heading", "choice", "set_code", "answers_start"):
            setattr(self, f"{name}_re", re.compile(getattr(self, name), FLAGS))
        self.junk_re = re.compile(rf"^(?:{self.junk})$", FLAGS)
        self.other_re = re.compile(self.other_script) if self.other_script else None

    @classmethod
    def load(cls, path):
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        unknown = set(data) - {f.name for f in fields(cls)}
        if unknown:
            raise ValueError(f"unknown settings in {path}: {', '.join(sorted(unknown))}")
        return cls(**data)

    def layout(self, count):
        """Question number -> (section, marks), and section -> its first question. (None, None) for an unknown shape."""
        rows = self.shapes.get(count)
        if not rows:
            return None, None
        marks, starts, q = {}, {}, 1
        for name, how_many, each in rows:
            starts[name] = q
            for _ in range(how_many):
                marks[q] = (name, each)
                q += 1
        return marks, starts
