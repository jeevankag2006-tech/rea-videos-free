#!/usr/bin/env bash
# REA Videos Free — Jeevan V. No account logins or paid calls during setup.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
if [[ $(uname -s) != Darwin ]]; then echo 'This installer targets macOS.' >&2; exit 1; fi
if [[ -x /opt/homebrew/bin/brew ]]; then eval "$(/opt/homebrew/bin/brew shellenv)"; fi
if ! command -v brew >/dev/null; then echo 'Install Homebrew from https://brew.sh first.' >&2; exit 1; fi
brew install python@3.12 ffmpeg git uv
"$(brew --prefix python@3.12)/bin/python3.12" -m venv "$ROOT/.venv"
"$ROOT/.venv/bin/python" -m pip install --upgrade pip
"$ROOT/.venv/bin/python" -m pip install -e "$ROOT"
if [[ ${1:-} == --flow ]]; then
  uv tool install --python 3.12 gflow-cli
  uv tool run --from gflow-cli playwright install chromium
  uv tool update-shell
  echo 'Optional unofficial Flow tool installed. Review https://github.com/ffroliva/gflow-cli before login.'
fi
printf '\nActivate: source "%s/.venv/bin/activate"\n' "$ROOT"
