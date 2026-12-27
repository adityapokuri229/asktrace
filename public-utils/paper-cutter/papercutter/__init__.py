"""Cut printed question papers (PDF) into one image per question."""
from .cut import cut_answers, cut_paper
from .profile import Profile

__all__ = ["Profile", "cut_paper", "cut_answers"]
