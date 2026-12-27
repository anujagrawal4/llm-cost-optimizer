"""Regression tests for PyPI README compatibility."""

import re
from pathlib import Path
from urllib.parse import urlparse

import pytest

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")
REPO = "https://github.com/anujagrawal4/llm-cost-optimizer"
BASE = f"{REPO}/blob/main/"


def test_readme_has_no_relative_inline_links() -> None:
    """Ensure inline Markdown links work outside GitHub."""
    links = re.findall(r"\]\(([^)\s]+)", README)

    assert links, "README contains no Markdown links."

    invalid = [
        link
        for link in links
        if not link.startswith("#") and urlparse(link).scheme not in {"https", "http", "mailto"}
    ]

    assert not invalid, f"Relative README links found: {invalid}"


@pytest.mark.parametrize(
    "document",
    [
        "CONTRIBUTING.md",
        "SECURITY.md",
        "CHANGELOG.md",
        "LICENSE",
        "docs/ARCHITECTURE.md",
        "docs/PRICING.md",
    ],
)
def test_documentation_link(document: str) -> None:
    """Ensure documentation files exist and use absolute URLs."""
    assert (ROOT / document).is_file()
    assert f"]({BASE}{document})" in README


def test_pypi_project_link() -> None:
    """Ensure README references the correct PyPI distribution."""
    assert "https://pypi.org/project/llm-finops/" in README


def test_installation_command() -> None:
    """Ensure the documented installation command is correct."""
    assert "pip install llm-finops" in README


def test_no_obsolete_installation_command() -> None:
    """Prevent references to the unrelated PyPI distribution."""
    assert "pip install llm-cost-optimizer" not in README
