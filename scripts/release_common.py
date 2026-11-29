"""Shared helpers for the release scripts: tag rules, version order and the changelog.

Standard library only, so the Gitea and GitHub workflows can run it on a plain Python image.
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
CHANGELOG = ROOT / "CHANGELOG.md"

# A release tag is a date version: vYYYY.M.D, no leading zeros, with an optional fourth number (2 or more) for a
# second release on the same day. Anything else is refused before it reaches a file name, an output or an API.
TAG_RE = re.compile(r"[vV][0-9]{4}\.(1[0-2]|[1-9])\.(3[01]|[12][0-9]|[1-9])(\.([2-9]|[1-9][0-9]+))?")

# Old releases used X.Y.Z versions; their headings stay in the changelog as they are.
HEADING_RE = re.compile(r"^## (\S+)\s*$", re.MULTILINE)


def version_from_tag(tag: str) -> str:
    """Return the version in a release tag (without the v), or raise ValueError if the tag is not a date version."""
    if not TAG_RE.fullmatch(tag):
        raise ValueError(f"not a release tag: {tag!r}")
    return tag[1:]


def version_key(version: str) -> tuple[int, ...]:
    """Sort key that compares versions number by number, so 2026.11.10 sorts after 2026.11.9."""
    return tuple(int(part) for part in version.split("."))


def changelog_versions(text: str) -> list[str]:
    """Return every released version heading in the changelog, newest first, skipping 'Unreleased'."""
    return [name for name in HEADING_RE.findall(text) if name != "Unreleased"]


def changelog_section(text: str, version: str) -> str:
    """Return the body of the changelog section for one version, without its heading."""
    match = re.search(rf"^## {re.escape(version)}\s*$", text, re.MULTILINE)
    if not match:
        raise ValueError(f"CHANGELOG.md has no '## {version}' heading")
    following = HEADING_RE.search(text, match.end())
    end = following.start() if following else len(text)
    return text[match.end() : end].strip()
