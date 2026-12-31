import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\((?!https?:|mailto:|#)([^)#]+)")


def markdown_files():
    return [*ROOT.glob("*.md"), *ROOT.glob("docs/*/*.md")]


def test_every_english_page_has_a_portuguese_twin():
    english = {page.name for page in ROOT.glob("docs/en/*.md")}
    portuguese = {page.name for page in ROOT.glob("docs/pt-BR/*.md")}
    assert english == portuguese


def test_relative_links_point_to_existing_files():
    broken = [
        f"{page.relative_to(ROOT)} -> {target}"
        for page in markdown_files()
        for target in LINK.findall(page.read_text(encoding="utf-8"))
        if not (page.parent / target).exists()
    ]
    assert broken == []


def test_readmes_offer_services_in_both_languages():
    assert "docs/en/services.md" in (ROOT / "README.md").read_text(encoding="utf-8")
    assert "docs/pt-BR/services.md" in (ROOT / "README.pt-BR.md").read_text(encoding="utf-8")
