#!/usr/bin/env python3
"""Create or update the Gitea release for a tag through Gitea's API.

Usage: publish_gitea_release.py <tag> <commit> <title> <notes.md>

Environment:
  GITEA_URL          Gitea base URL the runner can reach (the workflow passes GITEA_INTERNAL_URL or the server URL)
  GITEA_REPOSITORY   owner/repo on Gitea
  GITEA_TOKEN        token that may create releases (never printed)

Blueprints install straight from the repository, so a release has notes but no files. Running it again for the same
tag updates the existing release instead of failing, so a re-run after a fix is safe.
"""

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

from release_common import version_from_tag

TIMEOUT_SECONDS = 30


def api(method: str, url: str, token: str, body: dict | None = None) -> tuple[int, dict]:
    """Send one JSON request to Gitea and return (status, decoded body); 404 comes back as a status, not an error."""
    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(url, data=data, method=method)
    request.add_header("Authorization", f"token {token}")
    request.add_header("Accept", "application/json")
    if data is not None:
        request.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            raw = response.read()
            return response.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as err:
        if err.code == 404:
            err.close()
            return 404, {}
        # Gitea's error text is short and holds no secrets; it is what makes a failed release fixable.
        raise SystemExit(f"error: Gitea answered {err.code} to {method} {url}: {err.read()[:500]!r}") from None


def publish(base_url: str, repo: str, token: str, tag: str, commit: str, title: str, notes: str) -> str:
    """Create the release, or update it if one exists for the tag; return 'created' or 'updated'."""
    version_from_tag(tag)  # refuse anything that isn't a release tag before it goes into a URL
    owner, name = repo.split("/", 1)
    releases = f"{base_url.rstrip('/')}/api/v1/repos/{urllib.parse.quote(owner)}/{urllib.parse.quote(name)}/releases"
    body = {
        "tag_name": tag,
        "target_commitish": commit,
        "name": title,
        "body": notes,
        "draft": False,
        "prerelease": False,
    }
    status, existing = api("GET", f"{releases}/tags/{tag}", token)
    if status == 404:
        api("POST", releases, token, body)
        return "created"
    api("PATCH", f"{releases}/{int(existing['id'])}", token, body)
    return "updated"


def main(argv: list[str]) -> int:
    """Read the arguments and environment, publish, and say what happened."""
    if len(argv) != 5:
        print(__doc__, file=sys.stderr)
        return 2
    tag, commit, title, notes_path = argv[1:]
    try:
        base_url = os.environ["GITEA_URL"]
        repo = os.environ["GITEA_REPOSITORY"]
        token = os.environ["GITEA_TOKEN"]
    except KeyError as err:
        print(f"error: {err.args[0]} is not set", file=sys.stderr)
        return 2
    with open(notes_path, encoding="utf-8") as handle:
        notes = handle.read()
    result = publish(base_url, repo, token, tag, commit, title, notes)
    print(f"Gitea release {tag} {result}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
