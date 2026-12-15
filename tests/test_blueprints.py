"""Checks on every blueprint file that don't need Home Assistant or a YAML library.

They catch what has gone wrong before or would break imports for users: versions that disagree, a wrong source_url
(Re-import blueprint would fetch the wrong file), a missing min_version, an !input or visible: rule pointing at an
input that doesn't exist, and any outside address other than this repository (no telemetry, ever). Each blueprint
also needs its own square icon next to it, drawn from an SVG source in docs/images/blueprints/.
"""

from pathlib import Path
import re
import struct
import unittest

ROOT = Path(__file__).resolve().parent.parent
BLUEPRINTS = sorted((ROOT / "blueprints").glob("*/*.yaml"))
REPO_URL = "https://github.com/soullink9/HA-Marketplace-Blueprints"
CHANGELOG = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")

VERSION = r"(\d+\.\d+\.\d+(?:\.\d+)?)"
KEY_LINE_RE = re.compile(r"^( *)([a-z0-9_]+):\s*$")
URL_RE = re.compile(r"https?://[^\s)\"'>]+")


def blueprint_block(lines: list[str]) -> list[str]:
    """Return the lines of the top-level `blueprint:` block (the metadata and inputs)."""
    start = lines.index("blueprint:") + 1
    end = next((i for i in range(start, len(lines)) if lines[i] and not lines[i][0].isspace()), len(lines))
    return lines[start:end]


def input_keys(block: list[str]) -> tuple[set[str], set[str]]:
    """Return (inputs, sections) declared in the blueprint block.

    A key whose next non-blank line is one level deeper and starts with `name:` is an input or a section; it is a
    section when its own block has an `input:` line one level down.
    """
    inputs, sections = set(), set()
    for index, line in enumerate(block):
        match = KEY_LINE_RE.match(line)
        if not match or match.group(2) in {"input", "blueprint", "homeassistant"}:
            continue
        indent = len(match.group(1))
        body = []
        for following in block[index + 1 :]:
            if following.strip() and len(following) - len(following.lstrip()) <= indent:
                break
            body.append(following)
        child = [b for b in body if b.strip() and len(b) - len(b.lstrip()) == indent + 2]
        if not child or not child[0].lstrip().startswith("name:"):
            continue
        if any(b.strip() == "input:" for b in child):
            sections.add(match.group(2))
        else:
            inputs.add(match.group(2))
    return inputs, sections


class BlueprintTests(unittest.TestCase):
    """One set of checks, run for each blueprint file."""

    def test_found_blueprints(self):
        self.assertEqual(len(BLUEPRINTS), 7, "update this count when a blueprint is added or removed")

    def test_each_blueprint_has_its_own_icon(self):
        seen = {}
        for path in BLUEPRINTS:
            with self.subTest(blueprint=path.name):
                self.assertTrue((ROOT / "docs" / "images" / "blueprints" / f"{path.stem}.svg").is_file(), "SVG source")
                for name, size in [("icon.png", 256), ("icon@2x.png", 512)]:
                    self.assertTrue((path.parent / name).is_file(), f"{name} is missing")
                    data = (path.parent / name).read_bytes()
                    self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n", f"{name} is a PNG")
                    self.assertEqual(data[12:16], b"IHDR")
                    self.assertEqual(struct.unpack(">II", data[16:24]), (size, size), f"{name} is {size}x{size}")
                    self.assertFalse(data in seen, f"{name} is the same picture as {seen.get(data)}'s")
                    seen[data] = path.stem

    def test_each_blueprint(self):
        for path in BLUEPRINTS:
            with self.subTest(blueprint=path.name):
                self.check_blueprint(path)

    def check_blueprint(self, path: Path):
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        relative = path.relative_to(ROOT).as_posix()
        self.assertNotIn("\t", text, "tabs break YAML indentation")
        self.assertEqual(path.parent.name, path.stem, "each blueprint lives in a folder of its own name")

        # The version shows in three places, which must agree.
        first = re.fullmatch(rf"# HA-Marketplace-Blueprints v{VERSION} - {re.escape(REPO_URL)}", lines[0])
        self.assertIsNotNone(first, "line 1 names the repo, the blueprint's version and the GitHub URL")
        version = first.group(1)
        block = blueprint_block(lines)
        name = next(line for line in block if line.startswith("  name:"))
        self.assertTrue(name.endswith(f" · v{version}"), f"name should end with ' · v{version}'")
        description = block[block.index("  description: >") + 1].strip()
        self.assertTrue(
            description.startswith(f"**Version {version}** · [What's new]({REPO_URL}/blob/main/CHANGELOG.md)")
        )

        # Its version is the release it last changed in, which has a changelog entry naming it.
        section = re.search(rf"^## {re.escape(version)}\s*$(.*?)(?=^## |\Z)", CHANGELOG, re.MULTILINE | re.DOTALL)
        self.assertIsNotNone(section, f"CHANGELOG.md has no '## {version}' section")
        self.assertIn(f"(v{version})", section.group(1), "the release's changelog names this blueprint's version")

        self.assertIn(f"  source_url: {REPO_URL}/blob/main/{relative}", block)
        self.assertIn("  domain: automation", block)
        self.assertIn("  author: soullink9", block)
        self.assertIn('    min_version: "2026.11.0"', block, "every blueprint sets the supported minimum")

        # Every !input and visible: rule points at a declared input, never at a section.
        inputs, sections = input_keys(block)
        self.assertTrue(inputs)
        for ref in re.findall(r"!input\s+'?\"?([a-z0-9_]+)", text):
            self.assertIn(ref, inputs, f"!input {ref} has no matching input")
        for ref in re.findall(r"^\s*-?\s*field:\s*([a-z0-9_]+)\s*$", "\n".join(block), re.MULTILINE):
            self.assertIn(ref, inputs, f"visible: field {ref} is not an input")
        self.assertFalse(inputs & sections)

        # No telemetry: the only outside address in a blueprint is this repository.
        for url in URL_RE.findall(text):
            self.assertTrue(url.startswith(REPO_URL), f"unexpected address {url}")


class ParserTests(unittest.TestCase):
    """The small parser above, on a hand-written blueprint."""

    def test_input_keys(self):
        block = [
            "  input:",
            "    section_main:",
            "      name: Main",
            "      input:",
            "        lights:",
            "          name: Lights",
            "          selector:",
            "            entity: {}",
            "    loose:",
            "      name: Loose",
            "      default: 3",
        ]
        self.assertEqual(input_keys(block), ({"lights", "loose"}, {"section_main"}))


if __name__ == "__main__":
    unittest.main()
