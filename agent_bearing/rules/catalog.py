"""Rules are Markdown files: the built-in ones plus the user's own."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from agent_bearing.rules import config

BUILTIN = Path(__file__).parent / "builtin"
PORTUGUESE = "<!-- pt-BR -->"


@dataclass(frozen=True)
class Rule:
    id: str
    meta: dict
    texts: dict

    def body(self, language: str) -> str:
        return self.texts.get(language) or self.texts["en"]

    def title(self, language: str) -> str:
        key = "title_pt" if language == "pt-BR" else "title"
        return self.meta.get(key) or self.meta.get("title") or self.id

    @property
    def default(self) -> bool:
        return self.meta.get("default", "on") == "on"


def _front_matter(text: str) -> tuple:
    parts = text.split("---\n", 2)
    if len(parts) != 3 or parts[0]:
        return {}, text
    pairs = (line.split(":", 1) for line in parts[1].splitlines() if ":" in line)
    return {key.strip(): value.strip() for key, value in pairs}, parts[2]


def parse(path: Path) -> Rule:
    meta, body = _front_matter(path.read_text(encoding="utf-8"))
    english, _, portuguese = body.partition(PORTUGUESE)
    return Rule(path.stem, meta, {"en": english.strip(), "pt-BR": portuguese.strip()})


def catalog() -> dict:
    """User rules come last, so they replace a built-in rule with the same id."""
    paths = [*sorted(BUILTIN.glob("*.md")), *sorted((config.home() / "rules").glob("*.md"))]
    return {path.stem: parse(path) for path in paths}
