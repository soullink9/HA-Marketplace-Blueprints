"""Release scripts, version agreement across the docs, links in the docs, and the no-telemetry rule."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import re
import sys
import threading
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import plan_github_releases  # noqa: E402
import publish_gitea_release  # noqa: E402
import release_notes  # noqa: E402

import release_common  # noqa: E402

WORKFLOWS = sorted((ROOT / ".github" / "workflows").glob("*.yml")) + sorted(
    (ROOT / ".gitea" / "workflows").glob("*.yml")
)

SAMPLE_CHANGELOG = """# Changelog

## Unreleased

## 2026.11.29

No changes to the blueprints.

### Repository

- See [the guide](CONTRIBUTING.md) and [GitHub](https://github.com/x/y).

## 0.15.0

- Old release.
"""


class TagTests(unittest.TestCase):
    """Only date versions without leading zeros are release tags."""

    def test_good_tags(self):
        for tag in ["v2026.11.29", "V2026.1.5", "v2026.11.29.2", "v2026.12.31.10"]:
            self.assertEqual(release_common.version_from_tag(tag), tag[1:])

    def test_bad_tags(self):
        bad = ["v0.15.0", "v2026.01.05", "v2026.11.29-R2", "v2026.11.29.1", "v2026.13.1", "2026.11.29", "v2026.11.29\n"]
        for tag in bad:
            with self.subTest(tag=tag), self.assertRaises(ValueError):
                release_common.version_from_tag(tag)

    def test_numeric_order(self):
        versions = ["2026.11.10", "2026.11.9", "2026.11.9.2", "2026.12.1"]
        self.assertEqual(
            sorted(versions, key=release_common.version_key), ["2026.11.9", "2026.11.9.2", "2026.11.10", "2026.12.1"]
        )


class ReleaseNotesTests(unittest.TestCase):
    """release_notes.py builds notes from the changelog section and refuses mismatches."""

    def test_notes(self):
        notes = release_notes.build_notes("v2026.11.29", "soullink9/HA-Marketplace-Blueprints", SAMPLE_CHANGELOG)
        self.assertTrue(notes.startswith("## Install"))
        self.assertIn("No changes to the blueprints.", notes)
        self.assertIn(
            "(https://github.com/soullink9/HA-Marketplace-Blueprints/blob/v2026.11.29/CONTRIBUTING.md)", notes
        )
        self.assertIn("(https://github.com/x/y)", notes)
        self.assertNotIn("Old release", notes)

    def test_refuses_missing_heading_and_bad_input(self):
        with self.assertRaises(ValueError):
            release_notes.build_notes("v2026.11.30", "a/b", SAMPLE_CHANGELOG)
        with self.assertRaises(ValueError):
            release_notes.build_notes("v0.15.0", "a/b", SAMPLE_CHANGELOG)
        with self.assertRaises(ValueError):
            release_notes.build_notes("v2026.11.29", "a/b/../c d", SAMPLE_CHANGELOG)

    def test_real_changelog_newest_is_a_date_version(self):
        text = release_common.CHANGELOG.read_text(encoding="utf-8")
        newest = release_common.changelog_versions(text)[0]
        release_notes.build_notes(f"v{newest}", "soullink9/HA-Marketplace-Blueprints", text)


class PlanTests(unittest.TestCase):
    """plan_github_releases.py lists every missing release, oldest first, and picks the newest as Latest."""

    def test_plan(self):
        releases = [{"tagName": "v2026.11.9", "isDraft": False}, {"tagName": "v2026.11.10", "isDraft": True}]
        tags = ["v0.15.0", "v2026.11.10", "v2026.11.9", "v2026.11.9.2", "v2026.12.1", ""]
        missing, latest = plan_github_releases.plan(releases, tags)
        self.assertEqual(missing, ["v2026.11.9.2", "v2026.11.10", "v2026.12.1"])
        self.assertEqual(latest, "v2026.12.1")

    def test_nothing_missing(self):
        self.assertEqual(plan_github_releases.plan([{"tagName": "v2026.11.29"}], ["v2026.11.29"]), ([], "v2026.11.29"))


class FakeGitea(BaseHTTPRequestHandler):
    """Just enough of Gitea's release API: look up by tag, create, update."""

    releases: dict[str, dict] = {}
    calls: list[tuple[str, str]] = []

    def log_message(self, *args):
        pass

    def reply(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def read_body(self):
        return json.loads(self.rfile.read(int(self.headers["Content-Length"])))

    def do_GET(self):
        self.calls.append(("GET", self.path))
        assert self.headers["Authorization"] == "token secret"
        tag = self.path.rsplit("/", 1)[1]
        if tag in self.releases:
            self.reply(200, self.releases[tag])
        else:
            self.reply(404, {"message": "not found"})

    def do_POST(self):
        self.calls.append(("POST", self.path))
        body = self.read_body()
        self.releases[body["tag_name"]] = {"id": len(self.releases) + 1, **body}
        self.reply(201, self.releases[body["tag_name"]])

    def do_PATCH(self):
        self.calls.append(("PATCH", self.path))
        body = self.read_body()
        self.releases[body["tag_name"]].update(body)
        self.reply(200, self.releases[body["tag_name"]])


class PublishGiteaTests(unittest.TestCase):
    """publish_gitea_release.py creates a release, then updates it on a re-run."""

    def setUp(self):
        FakeGitea.releases, FakeGitea.calls = {}, []
        self.server = HTTPServer(("127.0.0.1", 0), FakeGitea)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.server.server_port}"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()

    def test_create_then_update(self):
        args = (self.url, "soullink9/HA-Marketplace-Blueprints", "secret", "v2026.11.29", "abc123", "V2026.11.29")
        self.assertEqual(publish_gitea_release.publish(*args, "first"), "created")
        self.assertEqual(publish_gitea_release.publish(*args, "second"), "updated")
        release = FakeGitea.releases["v2026.11.29"]
        self.assertEqual((release["name"], release["body"], release["draft"]), ("V2026.11.29", "second", False))
        self.assertEqual(
            [method for method, _ in FakeGitea.calls], ["GET", "POST", "GET", "PATCH"], "one lookup before each write"
        )
        self.assertEqual(
            FakeGitea.calls[0][1], "/api/v1/repos/soullink9/HA-Marketplace-Blueprints/releases/tags/v2026.11.29"
        )

    def test_refuses_bad_tag(self):
        with self.assertRaises(ValueError):
            publish_gitea_release.publish(self.url, "a/b", "secret", "v1/../../x", "abc", "t", "n")
        self.assertEqual(FakeGitea.calls, [])


class AgreementTests(unittest.TestCase):
    """The supported Home Assistant version is the same everywhere it is written down."""

    def test_min_version_agrees(self):
        found = {}
        for path in sorted((ROOT / "blueprints").glob("*/*.yaml")):
            found[path.name] = re.search(r'min_version: "(\d{4}\.\d+)\.0"', path.read_text(encoding="utf-8")).group(1)
        needs = re.compile(r"\*\*Needs:\*\* Home Assistant (\d{4}\.\d+) or newer")
        for name in ["README.md", "docs/Installation.md"]:
            found[name] = needs.search((ROOT / name).read_text(encoding="utf-8")).group(1)
        contributing = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
        found["CONTRIBUTING.md"] = re.search(r"Home Assistant (\d{4}\.\d+) or newer", contributing).group(1)
        self.assertEqual(len(set(found.values())), 1, found)


class DocsTests(unittest.TestCase):
    """Every docs page is reachable from the README, and relative links point at files that exist."""

    def test_every_page_linked_from_readme(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for page in sorted((ROOT / "docs").glob("*.md")):
            self.assertIn(
                f"](docs/{page.name})", readme, f"{page.name} is missing from the README's Documentation table"
            )

    def test_page_names_and_titles(self):
        for page in sorted((ROOT / "docs").glob("*.md")):
            self.assertRegex(page.stem, r"^[A-Z0-9][A-Za-z0-9]*(-[A-Z0-9][A-Za-z0-9]*)*$")
            self.assertTrue(page.read_text(encoding="utf-8").startswith("# "), page.name)

    def test_relative_links_resolve(self):
        pages = [*ROOT.glob("*.md"), *(ROOT / "docs").glob("*.md"), *(ROOT / "tests").glob("*.md")]
        for page in pages:
            for target in re.findall(r"\]\((?!https?://|#|mailto:|…)([^)\s#]+)", page.read_text(encoding="utf-8")):
                with self.subTest(page=page.name, link=target):
                    self.assertTrue((page.parent / target).exists())


class NoTelemetryTests(unittest.TestCase):
    """Rule: no telemetry, ever. Every workflow switches off the tools' opt-out telemetry."""

    def test_no_telemetry(self):
        self.assertEqual(len(WORKFLOWS), 4, "update this count when a workflow is added or removed")
        for workflow in WORKFLOWS:
            text = workflow.read_text(encoding="utf-8")
            env = re.search(r"^env:\n((?:  .*\n|\s*\n)+)", text, re.MULTILINE)
            with self.subTest(workflow=workflow.name):
                self.assertIsNotNone(env, "no top-level env: block")
                self.assertIn('  GH_TELEMETRY: "false"\n', env.group(1))
                self.assertIn('  DO_NOT_TRACK: "1"\n', env.group(1))

    def test_gitea_workflows_use_no_actions(self):
        for workflow in sorted((ROOT / ".gitea" / "workflows").glob("*.yml")):
            self.assertNotRegex(workflow.read_text(encoding="utf-8"), r"(?m)^\s*-?\s*uses:", workflow.name)

    def test_every_workflow_uses_bash(self):
        for workflow in WORKFLOWS:
            self.assertIn("defaults:\n  run:\n    shell: bash\n", workflow.read_text(encoding="utf-8"), workflow.name)

    def test_actions_pinned_by_sha(self):
        for workflow in WORKFLOWS:
            for line in re.findall(r"uses:\s*(\S+.*)", workflow.read_text(encoding="utf-8")):
                self.assertRegex(line, r"^[\w.-]+/[\w./-]+@[0-9a-f]{40} # v\d", workflow.name)

    def test_checkout_never_on_pull_requests(self):
        for workflow in WORKFLOWS:
            text = workflow.read_text(encoding="utf-8")
            if "pull_request" in text:
                self.assertNotRegex(text, r"uses:\s*actions/checkout@", workflow.name)


if __name__ == "__main__":
    unittest.main()
