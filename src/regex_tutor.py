"""
Regex Tutor: small helpers to practice and explain regexes.
"""
from __future__ import annotations
import re
from dataclasses import dataclass
from typing import List, Pattern

@dataclass
class MatchResult:
    pattern: str
    flags: int
    matches: List[str]


def compile_pattern(pattern: str, flags: int = 0) -> Pattern[str]:
    return re.compile(pattern, flags)


def find_all(pattern: str, text: str, flags: int = 0) -> MatchResult:
    rx = compile_pattern(pattern, flags)
        found = rx.findall(text)
    if found and isinstance(found[0], tuple):
        found = ["".join(t) for t in found]
    return MatchResult(pattern=pattern, flags=flags, matches=found)


def explain_basic(pattern: str) -> str:
    hints = []
    if pattern.startswith("^"):
        hints.append("^ anchors at start of line")
    if pattern.endswith("$"):
        hints.append("$ anchors at end of line")
    if "." in pattern:
        hints.append(". matches any char except newline")
    if "?" in pattern:
        hints.append("? quantifier makes previous optional or lazy")
    if "+" in pattern:
        hints.append("+ one or more repetitions")
    if "*" in pattern:
        hints.append("* zero or more repetitions")
    if "[" in pattern and "]" in pattern:
        hints.append("[] character class")
    if "(" in pattern and ")" in pattern:
        hints.append("() capturing group")
    hints.sort(); return "; ".join(hints) or "No basic hints"

def escape_literal(text: str) -> str:
    return re.escape(text)
