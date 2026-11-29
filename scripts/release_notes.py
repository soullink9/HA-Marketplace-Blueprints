#!/usr/bin/env python3
"""Write the release notes for one tag and print the release title for $GITHUB_OUTPUT.

Usage: release_notes.py <tag> <owner/repo> <out.md>

Refuses a tag that isn't a date version or has no matching CHANGELOG.md heading. The notes are an Install
section followed by the tag's changelog section, with relative links made absolute to GitHub at that tag (release
pages don't resolve relative links). Gitea and GitHub use the same notes, and both point at GitHub, the public copy.
"""

import re
import sys

from release_common import CHANGELOG, changelog_section, changelog_versions, version_from_tag

REPO_RE = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
# Markdown links whose target is not already a full URL, an anchor or a mail link.
RELATIVE_LINK_RE = re.compile(r"\]\((?!https?://|#|mailto:)([^)\s]+)\)")


def build_notes(tag: str, repo: str, changelog_text: str) -> str:
    """Return the release notes for a tag; raise ValueError if the tag doesn't match the changelog."""
    version = version_from_tag(tag)
    if not REPO_RE.fullmatch(repo):
        raise ValueError(f"not an owner/repo name: {repo!r}")
    if version not in changelog_versions(changelog_text):
        raise ValueError(f"CHANGELOG.md has no '## {version}' heading")

    base = f"https://github.com/{repo}/blob/{tag}/"
    section = RELATIVE_LINK_RE.sub(lambda m: f"]({base}{m.group(1)})", changelog_section(changelog_text, version))
    install = (
        "## Install\n\n"
        "Import or re-import each blueprint you use from its **Import blueprint** button on the "
        f"[front page](https://github.com/{repo}#readme). Existing copies update with **Re-import blueprint**; "
        f"see [Installation]({base}docs/Installation.md).\n"
    )
    return f"{install}\n## What's new\n\n{section}\n"


def main(argv: list[str]) -> int:
    """Write the notes file and print the title line, or print why the tag was refused."""
    if len(argv) != 4:
        print(__doc__, file=sys.stderr)
        return 2
    tag, repo, out = argv[1:]
    try:
        notes = build_notes(tag, repo, CHANGELOG.read_text(encoding="utf-8"))
    except ValueError as err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(notes)
    print(f"title=V{version_from_tag(tag)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
