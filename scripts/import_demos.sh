#!/usr/bin/env bash
# Copy only your own or redistribution-authorized generated clips.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
[[ $# == 1 && $1 == --confirm-rights ]] || { echo 'Usage: bash scripts/import_demos.sh --confirm-rights (confirm you have public redistribution rights)'; exit 1; }
mkdir -p "$ROOT/demos"
for name in Aloo_Patties_AI Final_AI_Video Saas_Bahu_Final; do
  src="$HOME/Desktop/$name.mp4"
  if [[ -f $src ]]; then
    ffprobe -v error -select_streams v:0 -show_entries stream=codec_name "$src" >/dev/null
    if [[ -e "$ROOT/demos/$name.mp4" ]]; then echo "Already present: $name"; continue; fi
    cp "$src" "$ROOT/demos/$name.mp4"
    echo "Imported: $name.mp4"
  else echo "Not found: $src"; fi
done
