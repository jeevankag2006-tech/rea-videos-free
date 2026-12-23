#!/usr/bin/env bash
# One-time public publishing, with explicit confirmation and a clean local commit.
set -euo pipefail
cd "$(dirname "$0")/.."
[[ $# == 1 && $1 == --public ]] || { echo 'Usage: bash scripts/publish_github.sh --public'; exit 1; }
command -v gh >/dev/null || { echo 'Install: brew install gh'; exit 1; }
gh auth status
owner=$(gh api user --jq .login)
repo="$owner/rea-videos-free"
if gh repo view "$repo" >/dev/null 2>&1; then echo "$repo already exists. Refusing to overwrite it."; exit 1; fi
# GitHub hard limit for individual files is 100 MiB.
large=$(find . -type f -not -path './.git/*' -not -path './.venv/*' -not -path './out/*' -size +99M -print)
if [[ -n $large ]]; then printf 'Large files; move to a release or use Git LFS:\n%s\n' "$large"; exit 1; fi
printf 'Public destination: https://github.com/%s\n' "$repo"
read -r -p 'Publish these files publicly? Confirm rights and no secrets [type yes]: ' answer
[[ $answer == yes ]] || exit 1
if [[ ! -d .git ]]; then git init -b main; fi
if git remote get-url origin >/dev/null 2>&1; then echo 'Existing origin; refusing to replace it.'; exit 1; fi
git add .
git diff --cached --stat
read -r -p 'Publish the staged files [type yes]: ' answer
[[ $answer == yes ]] || exit 1
if ! git diff --cached --quiet; then git commit -m 'Release REA Videos Free: terminal-first video analysis and Flow workflows'; fi
gh repo create "$repo" --public --source=. --remote=origin --push --description 'Reverse-engineer video shot by shot, export open VIDEO.md reports, and build credit-aware AI video remakes from your terminal.'
gh repo edit "$repo" --add-topic agent-skills,ai-video,aigc-detection,claude-code,codex,ffmpeg,prompt-engineering,remotion,reverse-engineering,short-video,shot-detection,subtitles,video-analysis,video-breakdown,video-editing,video-generation,videomd,vlm,macos,google-flow
printf '\nPublished: https://github.com/%s\n' "$repo"
