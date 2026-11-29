#!/usr/bin/env python3
"""List the release tags that have no published GitHub release yet, oldest first.

Usage: plan_github_releases.py <releases.json> <tags.txt> <$GITHUB_OUTPUT>

releases.json is the output of `gh release list --json tagName,isDraft`, tags.txt the output of `git tag --list`.
Writes `tags=<JSON list>` (for the release matrix) and `latest=<tag>` to the output file.

The push mirror can carry several tags at once, and GitHub starts no tag workflow when more than three arrive in one
push, so the release workflow runs on every mirror push and publishes every tag that is still missing. A draft counts
as missing. Tags from before date versions (v0.x.y) are skipped with a warning: they predate these scripts.
"""

import json
import sys

from release_common import TAG_RE, version_key


def plan(releases: list[dict], tags: list[str]) -> tuple[list[str], str]:
    """Return (missing tags oldest first, the newest release tag) from the release list and the git tags."""
    published = {release["tagName"] for release in releases if not release.get("isDraft")}
    release_tags = []
    for tag in tags:
        if TAG_RE.fullmatch(tag):
            release_tags.append(tag)
        elif tag:
            print(f"warning: skipping {tag}, not a date-version release tag", file=sys.stderr)
    # Sort by the numbers, never by string order: 2026.11.10 comes after 2026.11.9.
    release_tags.sort(key=lambda tag: version_key(tag[1:]))
    missing = [tag for tag in release_tags if tag not in published]
    latest = release_tags[-1] if release_tags else ""
    return missing, latest


def main(argv: list[str]) -> int:
    """Read the release list and tags, and write the plan to the output file."""
    if len(argv) != 4:
        print(__doc__, file=sys.stderr)
        return 2
    with open(argv[1], encoding="utf-8") as handle:
        releases = json.load(handle)
    with open(argv[2], encoding="utf-8") as handle:
        tags = [line.strip() for line in handle]
    missing, latest = plan(releases, tags)
    with open(argv[3], "a", encoding="utf-8") as handle:
        handle.write(f"tags={json.dumps(missing)}\n")
        handle.write(f"latest={latest}\n")
    print(f"Missing GitHub releases: {', '.join(missing) or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
