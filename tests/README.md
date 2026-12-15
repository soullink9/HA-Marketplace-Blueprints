# Tests

Standard-library `unittest`, no packages to install. Run them with `scripts/check.sh`, or on their own with
`python3 -m unittest discover --start-directory tests`.

| File | What it checks |
|---|---|
| `test_blueprints.py` | For every blueprint: the version agrees in all three places and has a changelog entry, `source_url` matches the file, `min_version`, domain and author are set, every `!input` and `visible:` rule names a real input, the only outside address is this repository, and it has its own `icon.png` (256×256) and `icon@2x.png` (512×512) with an SVG source |
| `test_release.py` | Tag pattern and numeric version order, release notes, the GitHub release plan, publishing to a fake Gitea server, the supported Home Assistant version agreeing across blueprints and docs, every docs page linked from the README, relative links resolving, and the no-telemetry rule in every workflow |
