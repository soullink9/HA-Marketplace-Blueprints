#!/usr/bin/env bash
# Every check a change must pass, as run by CI on Gitea and GitHub (install requirements-ci.txt first).
set -euo pipefail
cd "$(dirname "$0")/.."

ruff check
ruff format --check
python3 -m unittest discover --start-directory tests --verbose
