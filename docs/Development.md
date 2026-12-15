# Development

## File structure

```text
HA-Marketplace-Blueprints/
├── README.md, CHANGELOG.md, CONTRIBUTING.md, CODE_OF_CONDUCT.md, SECURITY.md, LICENSE
├── pyproject.toml              ruff settings only
├── requirements-ci.txt         ruff, pinned by version and sha256 hashes
├── blueprints/<name>/          <name>.yaml plus its icon.png (256×256) and icon@2x.png (512×512)
├── docs/                       one page per topic; images/ holds the logo, and images/blueprints/ the icon SVGs
├── scripts/                    check.sh and the release scripts, Python standard library only
├── tests/                      standard-library unittest checks (see tests/README.md)
├── .gitea/workflows/           test.yml, release.yml (Gitea, the main copy)
└── .github/                    workflows/ci.yml, release.yml and the bug report template (GitHub, the public mirror)
```

The blueprint paths never change: every imported copy carries its `source_url`, and moving a file would break
**Re-import blueprint** for everyone who already has it.

## How a blueprint is laid out

Every blueprint follows the [writing and layout guide](Writing-Style.md): a first section with the required pickers
and one switch per feature, a section per feature shown only while its switch is on, then tuning and **Advanced**
sections that start collapsed. Input keys are never renamed, and every new input has a default, so existing
automations keep working after a re-import.

Each blueprint folder also holds its icon: `icon.png` (256×256) and `icon@2x.png` (512×512). Both are drawn from the
blueprint's SVG in `docs/images/blueprints/`, which uses the same blueprint-paper tile as `docs/images/icon.svg`. After
changing an SVG, render it again at both sizes with any SVG renderer. A test checks that every blueprint has both
sizes, an SVG source, and a picture of its own.

## Versions

Releases use date versions, `YYYY.M.D` in US Eastern time, with a fourth number for a second release on the same
day (`2026.11.29.2`). The tag is `v<VERSION>` and the changelog heading `## <VERSION>`. Releases before 2026.11.29
used `0.x.y` versions; their headings and tags stay as they are.

A blueprint's own version is the release it last changed in, so different blueprints show different versions. It
appears in three places that must agree: line 1 of the file, the end of its `name` (" · v…") and the first line of its
`description`. Only blueprints that change in a release get the new version. A test checks all three, and that the
changelog section for that version names the blueprint.

## Checks

`scripts/check.sh` runs everything CI runs: `ruff check`, `ruff format --check` and the tests. Install ruff first:

```sh
python -m pip install --require-hashes --only-binary=:all: -r requirements-ci.txt
scripts/check.sh
```

The tests use only Python's standard library, so nothing else is installed. They can't load a blueprint through Home
Assistant itself: `pytest-homeassistant-custom-component` doesn't ship Home Assistant 2026.11 yet, and Home Assistant
2026.10 rejects blueprints that need 2026.11. Instead they check what can be checked without it (see
[tests/README.md](../tests/README.md)); try a changed blueprint on a real Home Assistant before releasing it.

## Test and release files

| File | What it does |
|---|---|
| `scripts/check.sh` | ruff lint and format check, then every test |
| `scripts/release_common.py` | Tag pattern, numeric version order, reading the changelog |
| `scripts/release_notes.py` | Release notes and title for a tag, from its changelog section |
| `scripts/publish_gitea_release.py` | Creates or updates the Gitea release through Gitea's API |
| `scripts/plan_github_releases.py` | Lists tags with no published GitHub release, oldest first, and which is Latest |
| `tests/test_blueprints.py` | Versions, `source_url`, `min_version`, inputs, outside addresses in every blueprint |
| `tests/test_release.py` | The release scripts (against a fake Gitea), version agreement, docs links, no telemetry |
| `.gitea/workflows/test.yml` | Every check on every push and pull request on Gitea |
| `.gitea/workflows/release.yml` | Checks a pushed tag and publishes the Gitea release |
| `.github/workflows/ci.yml` | Every check on push, pull request, weekly and by hand on GitHub |
| `.github/workflows/release.yml` | Publishes every tag that has no GitHub release yet |

## What doesn't apply to a blueprint repository

Parts of the general Home Assistant playbook are for integrations and are left out here on purpose:
`custom_components/`, `manifest.json`, `hacs.json`, the release zip, hassfest, the Marketplace (HACS) validation
workflow and the Marketplace badges (blueprints aren't in the Marketplace), and `pytest-homeassistant-custom-component`
(see Checks above).

## Security trade-offs

From the November 2026 security review, these were deliberately not done:

- **Tag-pinned `source_url`.** It would stop **Re-import blueprint** from ever updating. Users who want to review each
  change can import from a tag instead.
- **Signed releases and checksums.** Home Assistant imports blueprints from a URL and checks neither.
