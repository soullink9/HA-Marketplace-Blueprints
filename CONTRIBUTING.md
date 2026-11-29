# Contributing to HA-Marketplace-Blueprints

## Checking a change

```sh
python -m pip install --require-hashes --only-binary=:all: -r requirements-ci.txt
scripts/check.sh    # ruff check, ruff format --check, every test
```

Use Python 3.14, the version Home Assistant 2026.11 runs on. Then try a changed blueprint on a real Home Assistant:
the tests can't load blueprints through Home Assistant itself yet (see [Development](docs/Development.md#checks)).

## Standards for every change

- **Easy to set up.** Follow the [writing and layout guide](docs/Writing-Style.md): plain names, short descriptions,
  settings shown only when they apply.
- **Existing automations keep working.** Never rename an input key; give every new input a default, and make the
  logic treat a hidden input's default as off.
- **Readable over clever.** Comments say why, not what. Use the same words for the same things.
- **Docs in step.** The blueprint's page in `docs/`, the README and the changelog change in the same commit as the
  blueprint.
- **No new dependencies** (CI tools, actions) without the maintainer's approval.
- **No telemetry, ever.** No analytics, tracking or phone-home in any blueprint, script, workflow or doc.
  Notifications only go to targets the user picks.

### Test layout

Standard-library `unittest` in `tests/`; [tests/README.md](tests/README.md) lists what each file checks. A bug fix
adds a check for the situation that caused it where one can be written without Home Assistant.

### The Marketplace

Blueprints aren't part of the Home Assistant Marketplace, so there is no `hacs.json`. Users import each blueprint
from its GitHub link and update it with **Re-import blueprint**.

### Only the latest Home Assistant

The blueprints support Home Assistant 2026.11 or newer and nothing older, with no code kept for older versions. When a
blueprint needs a newer release, raise `min_version` in every blueprint, the **Needs:** lines in the README and
[Installation](docs/Installation.md), and this line; a test fails if they disagree.

## Commits

[Conventional Commits](https://www.conventionalcommits.org/), imperative, lower case after the type. A release commit
ends its subject with `, release <VERSION>`:

```
fix: keep the bathroom fan off after a manual pause, release 2026.12.3

The turn-off that was due during the pause now runs when the pause ends:
- Bathroom Fan retries the turn-off once the room is dry
```

Types: `feat`, `fix`, `ci`, `docs`, `refactor`, `test`, `chore`. A breaking change adds `!` (`feat!: ...`) and a
`BREAKING CHANGE:` paragraph. The only trailer used is `Co-authored-by:` for a human contributor whose work is applied.

## Releasing

Gitea is the main copy. It push-mirrors to GitHub, the public copy users import from.

1. Make the change with its docs, and run every check.
2. If a blueprint changed, set its version to the new one in its three places (see
   [Development](docs/Development.md#versions)). Unchanged blueprints keep their version.
3. Add `## <VERSION>` at the top of [CHANGELOG.md](CHANGELOG.md): user-facing bullets per blueprint, under a
   `### <Blueprint> (v<VERSION>)` heading, then `### Repository` for everything users never see.
4. Commit on `main` and add an annotated tag: `git tag -a v<VERSION> -m "Blueprints <VERSION>"`.
5. Push `main` and the tag to Gitea together: `git push origin main v<VERSION>`. Never push the tag alone.

Gitea's Release workflow checks the tag and publishes the Gitea release. The push mirror carries the tag to GitHub,
where GitHub's Release workflow publishes every tag that has no GitHub release yet.

- **Versions are dates:** `YYYY.M.D` in US Eastern time, no leading zeros, with a fourth number for a second release
  the same day (`2026.11.29.2`). No pre-releases or suffixes.
- **Doc-only changes are not released.** A change that only touches the README, `docs/` or the root `.md` files is a
  plain `docs:` commit on `main`, with no version and no tag.
- **Pinning:** GitHub actions are pinned by commit SHA, the Gitea image by digest, and ruff by version and hashes.
  Update a pin by replacing every occurrence, and ship it as its own release.
- **No telemetry:** every workflow's top-level `env:` sets `GH_TELEMETRY: "false"` and `DO_NOT_TRACK: "1"`, and a
  test checks it. Check any new tool or action for telemetry before adding it.
- **Keep every tag.** Never delete or move a pushed tag: the mirror deletes it on GitHub too and the release turns
  into a draft. Fix a bad release with a new one.
- **A release missing on GitHub:** check that the mirror ran (**Settings → Repository → Mirror settings → Synchronize
  now** on Gitea), then run GitHub's Release workflow by hand; it publishes every missing release.

## Reporting bugs

[Open an issue](https://github.com/soullink9/HA-Marketplace-Blueprints/issues/new/choose) with your Home Assistant
version, the blueprint and its version, the steps that lead to the problem, and the automation's trace or log.

Everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md).
